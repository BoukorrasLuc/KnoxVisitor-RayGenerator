-- Ray Generator : réglages et calculs communs (solo, serveur et joueurs).
--
-- Le générateur à rayons est un vrai générateur du jeu (IsoGenerator) : l'objet d'inventaire
-- RayGenerator.RayGenerator a l'étiquette base:generator et une tuile (WorldObjectSprite) ; le poser le
-- change en IsoGenerator (IsoGridSquare.AddWorldInventoryItem, jeu 42.22.2). Le jeu retrouve ensuite le type
-- d'objet par le nom de la tuile (IsoGenerator.getGeneratorItemType) : c'est notre bruit (SoundRadius 4),
-- notre usure (ConditionLowerChanceOneIn 120) et notre objet quand on le ramasse.
--
-- Le réservoir du jeu fait toujours 10 (IsoGenerator.getMaxFuel, en dur). Ici, ce « carburant » est la
-- charge électrique : une cellule en vaut 10 / 20 = 0,5 (option CellsPerTank). La consommation est celle du
-- jeu (appareils branchés x option GeneratorFuelConsumption).
--
-- Cellules acceptées : la Cellule à rayons de ce mod (RayGenerator.RayCell) et, si Retro Ray Gun est actif, sa
-- Cellule d'énergie (RetroRayGun.EnergyCell), une cellule chacune. Pas la cellule du Ray Saber
-- (PlasmaSaber.SaberCell) : elle se recharge sur le chargeur de batterie du jeu, que ce générateur peut
-- alimenter ; l'accepter ferait un générateur sans fin.

RayGenerator = RayGenerator or {}
local RG = RayGenerator

RG.ITEM = "RayGenerator.RayGenerator"
RG.CELL = "RayGenerator.RayCell"
RG.RRG_CELL = "RetroRayGun.EnergyCell"
RG.SABER_CELL = "PlasmaSaber.SaberCell"
RG.KV_CORE = "KnoxVisitor.VisitorCore"   -- Knox Visitor : le Cœur du Visiteur (lien doux, voir RG.isFumelessCore)
-- Tuile du générateur posé : le générateur rouge du jeu tourné vers le sud. Le jeu ne pose jamais un
-- générateur avec cette tuile (MOGenerator.lua remplace ceux de la carte par Base.Generator, tuile _0), donc
-- elle ne désigne que le nôtre. Son modèle 3D est lié à la tuile par le bloc spriteModel du même nom
-- (RGEN_Models.txt).
RG.SPRITE = "appliances_misc_01_1"
RG.DEFAULT_CELLS = 20
RG.EPS = 1e-4

local function debugLog(msg)
    if getDebug() then
        print("[RayGenerator] " .. msg .. " (isClient=" .. tostring(isClient()) .. " isServer=" .. tostring(isServer()) .. ")")
    end
end
RG.log = debugLog

-- Option de partie (page « Ray Generator »), avec une valeur par défaut.
function RG.sandbox(name, default)
    local vars = SandboxVars and SandboxVars.RayGenerator
    if vars and vars[name] ~= nil then return vars[name] end
    return default
end

function RG.cellsPerTank()
    local n = math.floor(tonumber(RG.sandbox("CellsPerTank", RG.DEFAULT_CELLS)) or RG.DEFAULT_CELLS)
    if n < 5 then n = 5 end
    if n > 100 then n = 100 end
    return n
end

function RG.noFumes()
    return RG.sandbox("NoFumes", true) == true
end

local function itemExists(fullType)
    local sm = getScriptManager and getScriptManager()
    return sm ~= nil and sm:FindItem(fullType) ~= nil
end

-- Types de cellules acceptés, dans l'ordre où on les met (les nôtres d'abord).
function RG.cellTypes()
    local t = { RG.CELL }
    if RG.sandbox("RayGunCells", true) == true and itemExists(RG.RRG_CELL) then
        table.insert(t, RG.RRG_CELL)
    end
    return t
end

function RG.isCellType(fullType)
    for _, t in ipairs(RG.cellTypes()) do
        if t == fullType then return true end
    end
    return false
end

-- Le Cœur du Visiteur (mod Knox Visitor) est-il un générateur sans fumées ? Oui tant que son option « énergie sans
-- fin » (KnoxVisitor.CoreEnabled, activée par défaut) est active : Knox Visitor efface alors lui-même ses fumées. Il
-- ne compte donc pas comme « un autre générateur » dans le bâtiment ; sinon chacun des deux mods garderait les
-- fumées à cause de l'autre (bug trouvé le 2026-12-04, corrigé en 0.2.2). Option coupée : le Cœur brûle de
-- l'essence et fume comme les autres, il compte. Reconnu par le type que le jeu associe à sa tuile
-- (IsoGenerator.getGeneratorItemType, comme le nôtre) ; sans Knox Visitor, aucun générateur n'a ce type.
function RG.isFumelessCore(obj)
    if obj == nil or not instanceof(obj, "IsoGenerator") then return false end
    if obj:getGeneratorItemType() ~= RG.KV_CORE then return false end
    local vars = SandboxVars and SandboxVars.KnoxVisitor
    return not (vars ~= nil and vars.CoreEnabled == false)
end

-- Est-ce notre générateur ? (le type que le jeu associe à sa tuile)
function RG.isRayGenerator(obj)
    if obj == nil or not instanceof(obj, "IsoGenerator") then return false end
    return obj:getGeneratorItemType() == RG.ITEM
end

-- Charge d'une cellule, en unités du réservoir du jeu.
function RG.cellFuel(gen)
    local maxFuel = gen and gen:getMaxFuel() or 10
    return maxFuel / RG.cellsPerTank()
end

-- Nombre de cellules qu'on peut encore mettre sans en perdre.
function RG.cellsThatFit(gen)
    local room = gen:getMaxFuel() - gen:getFuel()
    if room <= 0 then return 0 end
    return math.floor(room / RG.cellFuel(gen) + RG.EPS)
end

-- Charge restante comptée en cellules (avec une décimale).
function RG.cellsInside(gen)
    return math.floor(gen:getFuel() / RG.cellFuel(gen) * 10 + 0.5) / 10
end

-- Répartit `want` cellules entre les types disponibles (avail[type] = nombre), les nôtres d'abord.
-- Rend une liste { {type=…, n=…}, … } et le total.
function RG.plan(avail, want)
    local out, total = {}, 0
    for _, t in ipairs(RG.cellTypes()) do
        local have = math.floor(tonumber(avail[t]) or 0)
        local n = math.min(have, want - total)
        if n > 0 then
            table.insert(out, { type = t, n = n })
            total = total + n
        end
        if total >= want then break end
    end
    return out, total
end

-- Autonomie en heures de jeu à la consommation actuelle (nil si elle ne baisse pas).
function RG.hoursLeft(gen)
    local rate = (tonumber(gen:getTotalPowerUsing()) or 0) * (tonumber(SandboxVars and SandboxVars.GeneratorFuelConsumption) or 0.1)
    if rate <= 0 then return nil end
    return gen:getFuel() / rate
end

-- Dernière charge connue du serveur (ModData de l'objet, sauvée avec lui ; jamais lue par les joueurs).
function RG.rememberFuel(gen)
    gen:getModData().RGEN_fuel = gen:getFuel()
end
