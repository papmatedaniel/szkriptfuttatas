-- CHARACTER: (Don't use weapons!)

-- Hero: -alkategória-


/*
lista
-- Hide Gauntlet: -al-alkategória-
--Debug.SetHeroWearingGauntletOfType('', EHand.HAND_RIGHT)
--Debug.SetHeroWearingGauntletOfType('', EHand.HAND_LEFT)
*/

local npcKarakterek = {
    ["Theresa"] = "CreatureVillagerScriptedTheresa",
    ["Logan"] = "CreatureVillagerScriptedLogan",
    ["Reaver"] = "ReaverTemplate",
    ["Elise"] = "CreatureVillagerElise",
    ["Elliot"] = "CreatureVillagerElliot",
    ["BennFinn"] = "CreatureVillagerScriptedBennFinn",
    ["Swift"] = "CreatureVillagerScriptedSwift",
    ["SirWalter"] = "CreatureVillagerScriptedSirWalterBase",
    ["ShadowSirWalter"] = "CreatureShadowSirWalter",
    ["Kalin"] = "CreatureVillagerScriptedKalin",
    ["Page"] = "CreatureVillagerScriptedPage",
    ["PageMasked"] = "CreatureVillagerScriptedPageMasked",
    ["PageUnMasked"] = "CreatureVillagerScriptedPageUnMasked",
    ["Boulder"] = "CreatureVillagerScriptedBoulder",
    ["Saker"] = "CreatureVillagerScriptedSaker"
}

-- Itt add meg, melyik NPC karakter legyen aktív
local valasztottNPC = "PageUnMasked"

if npcKarakterek[valasztottNPC] then
    Debug.ChangePlayerEntity(npcKarakterek[valasztottNPC])
else
    print("Érvénytelen NPC karakter: " .. valasztottNPC)
end


/*
Válaszd ki a Soldierst
*/


local albionKarakterek = {
    ["Soldier"] = "CreatureSoldier",
    ["SoldierElite"] = "CreatureSoldierElite"
}

local valasztottAlbion = "SoldierElite"

if albionKarakterek[valasztottAlbion] then
    Debug.ChangePlayerEntity(albionKarakterek[valasztottAlbion])
else
    print("Érvénytelen Albion karakter: " .. valasztottAlbion)
end



local loganKarakterek = {
    ["LoganSoldier"] = "CreatureLoganSoldier",
    ["LoganSoldierElite"] = "CreatureLoganSoldierElite",
    ["LoganSoldierPistolier"] = "CreatureLoganSoldierPistolier",
    ["LoganSoldierGrenadier"] = "CreatureLoganSoldierGrenadier"

}

local valasztottLogan = "LoganSoldier"

if loganKarakterek[valasztottLogan] then
    Debug.ChangePlayerEntity(loganKarakterek[valasztottLogan])
else
    print("Érvénytelen Logan karakter: " .. valasztottLogan)
end


-- Válassz monstert


local hobbesKarakterek = {
    ["Hobbe"] = "CreatureHobbe",
    ["HobbeAmbusher"] = "CreatureHobbeAmbusher",
    ["HobbeAmbusherElite"] = "CreatureHobbeAmbusherElite",
    ["HobbeIndoorAmbusher"] = "CreatureHobbeIndoorAmbusher",
    ["HobbeIndoorAmbusherElite"] = "CreatureHobbeIndoorAmbusherElite",
    ["HobbeEliteSniper"] = "CreatureHobbeEliteSniper",
    ["HobbeElite"] = "CreatureHobbeElite",
    ["HobbeCaster"] = "CreatureHobbeCaster",
    ["HobbeEliteCaster"] = "CreatureHobbeEliteCaster",
    ["HobbeSkeleton"] = "CreatureHobbeSkeleton",
    ["HobbeEliteSkeleton"] = "CreatureHobbeEliteSkeleton",
    ["HobbeBossSkeleton"] = "CreatureHobbeBossSkeleton"
}

local valasztottHobben = "HobbeAmbusherElite"

if hobbesKarakterek[valasztottHobben] then
    Debug.ChangePlayerEntity(hobbesKarakterek[valasztottHobben])
else
    print("Érvénytelen Logan karakter: " .. valasztottHobben)
end
