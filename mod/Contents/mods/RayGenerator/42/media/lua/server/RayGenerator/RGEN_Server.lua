-- Ray Generator : la surveillance du serveur (et du solo). Jamais chez un joueur en multijoueur.
--
-- 1. Pas de fumées. Le jeu rend un bâtiment « toxique » quand un générateur y tourne : à l'allumage et à
--    chaque heure de jeu (IsoGenerator.setActivated et IsoGenerator.update, jeu 42.22.2 ; seul IsoGenerator
--    appelle IsoBuilding.setToxic). Dans un bâtiment toxique, un personnage sans masque se fatigue puis perd de
--    la vie (IsoGameCharacter.updateInternal). À chaque tick, si un générateur à rayons allumé est dans un
--    bâtiment toxique et qu'AUCUN autre générateur qui fume n'y tourne (à essence ; le Cœur du Visiteur de Knox
--    Visitor ne compte pas tant qu'il est sans fumées : RG.isFumelessCore), on enlève le drapeau
--    (setToxic(false) prévient tous les joueurs). Le drapeau ne reste donc posé qu'un tick par heure.
-- 2. Rien d'autre que des cellules. Le serveur garde la dernière charge connue (ModData RGEN_fuel). La charge
--    ne doit que baisser (consommation calculée par le jeu, sur le serveur) ou monter par l'action « Insérer
--    des cellules » (qui met RGEN_fuel à jour). Toute autre hausse (essence versée par un joueur modifié,
--    valeur envoyée par un client : IsoGenerator.syncIsoObjectReceive l'accepte sans contrôle) est annulée.
-- 3. Trouver nos générateurs : ceux des cases qui se chargent (LoadGridsquare) et, chaque minute de jeu, la
--    liste des objets que la cellule met à jour (IsoCell.getProcessIsoObjects : un générateur s'y inscrit dans
--    IsoGenerator.addToWorld), pour ceux qu'on vient de poser.

if isClient() then return end

require "RayGenerator/RGEN_Core"

local RG = RayGenerator
RG.Server = RG.Server or {}
local S = RG.Server

S.known = {}          -- clé "x,y,z" -> générateur à rayons chargé
S.gasCache = {}       -- bâtiment -> { gas = bool, untilTick = n } : un autre générateur y tourne-t-il ?
S.tick = 0
S.CACHE_TICKS = 60

local function key(gen)
    local sq = gen:getSquare()
    if not sq then return nil end
    return sq:getX() .. "," .. sq:getY() .. "," .. sq:getZ()
end

function S.register(gen)
    if not RG.isRayGenerator(gen) then return false end
    local k = key(gen)
    if not k then return false end
    if S.known[k] ~= gen then
        S.known[k] = gen
        local md = gen:getModData()
        if md.RGEN_fuel == nil then RG.rememberFuel(gen) end
        RG.log("generator seen at " .. k .. ", fuel " .. string.format("%.2f", gen:getFuel()))
    end
    return true
end

-- Un autre générateur qui fume (ni à rayons, ni Cœur du Visiteur sans fumées) allumé dans ce bâtiment ?
function S.otherGeneratorRunning(building)
    local list = getCell():getProcessIsoObjects()
    for i = 0, list:size() - 1 do
        local o = list:get(i)
        if o and instanceof(o, "IsoGenerator") and o:isActivated() and not RG.isRayGenerator(o)
                and not RG.isFumelessCore(o) then
            local sq = o:getSquare()
            if sq and sq:getBuilding() == building then return true end
        end
    end
    return false
end

function S.clearFumes(gen)
    if not RG.noFumes() or not gen:isActivated() then return false end
    local sq = gen:getSquare()
    local b = sq and sq:getBuilding()
    if not b or not b:isToxic() then return false end
    local c = S.gasCache[b]
    if c and c.untilTick >= S.tick then
        if c.gas then return false end
    else
        local gas = S.otherGeneratorRunning(b)
        S.gasCache[b] = { gas = gas, untilTick = S.tick + S.CACHE_TICKS }
        if gas then return false end
    end
    b:setToxic(false)
    return true
end

function S.checkFuel(gen)
    local md = gen:getModData()
    local last = tonumber(md.RGEN_fuel)
    local fuel = gen:getFuel()
    if last == nil then
        RG.rememberFuel(gen)
        return false
    end
    if fuel > last + RG.EPS then
        gen:setFuel(last)
        RG.log("refused fuel change " .. string.format("%.3f -> %.3f", last, fuel))
        return true
    end
    if fuel < last - RG.EPS then md.RGEN_fuel = fuel end
    return false
end

function S.onTick()
    S.tick = S.tick + 1
    local gone = nil
    for k, gen in pairs(S.known) do
        if gen:getObjectIndex() == -1 or not gen:getSquare() then
            gone = gone or {}
            table.insert(gone, k)
        else
            S.checkFuel(gen)
            S.clearFumes(gen)
        end
    end
    if gone then
        for _, k in ipairs(gone) do S.known[k] = nil end   -- jamais pendant le parcours de pairs
    end
end

function S.scan()
    local list = getCell():getProcessIsoObjects()
    for i = 0, list:size() - 1 do
        local o = list:get(i)
        if o and instanceof(o, "IsoGenerator") then S.register(o) end
    end
    S.gasCache = {}
end

function S.onLoadGridsquare(sq)
    local objs = sq and sq:getSpecialObjects()
    if not objs then return end
    for i = 0, objs:size() - 1 do
        local o = objs:get(i)
        if o and instanceof(o, "IsoGenerator") then S.register(o) end
    end
end

Events.OnTick.Add(S.onTick)
Events.EveryOneMinute.Add(S.scan)
Events.LoadGridsquare.Add(S.onLoadGridsquare)
