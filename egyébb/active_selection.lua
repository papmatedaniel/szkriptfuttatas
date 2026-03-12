-- Ezt a fájlt a Python Script Manager generálta.-- Kérjük, NE módosítsa kézzel, hacsak nem tudja, mit csinál.
-- KONFIGURÁLT AKTÍV VÁLASZTÁSOK
local EHand = { HAND_RIGHT = 0, HAND_LEFT = 1 } -- Feltételezzük, hogy ez a LUA fájlban van definiálva.
function aktival(kategoria, nev, lista, aktFuggv)

    if lista and lista[nev] then

        print(string.format("[%s] Aktivált: %s", kategoria, nev))

        aktFuggv(lista[nev])

    else

        print(string.format("[%s] Hibás név vagy hiányzó lista: %s", kategoria, nev))

    end

end
-- [[ ADATOK ]] -------------------------------------------------------------
local npcKarakterek = {

    Theresa = "CreatureVillagerScriptedTheresa",

    Logan = "CreatureVillagerScriptedLogan",

    Reaver = "ReaverTemplate",

    Elise = "CreatureVillagerElise",

    Elliot = "CreatureVillagerElliot",

    BennFinn = "CreatureVillagerScriptedBennFinn",

    Swift = "CreatureVillagerScriptedSwift",

    SirWalter = "CreatureVillagerScriptedSirWalterBase",

    ShadowSirWalter = "CreatureShadowSirWalter",

    Kalin = "CreatureVillagerScriptedKalin",

    Page = "CreatureVillagerScriptedPage",

    PageMasked = "CreatureVillagerScriptedPageMasked",

    PageUnMasked = "CreatureVillagerScriptedPageUnMasked",

    Boulder = "CreatureVillagerScriptedBoulder",

    Saker = "CreatureVillagerScriptedSaker"

}
local albionKarakterek = {

    Soldier = "CreatureSoldier",

    SoldierElite = "CreatureSoldierElite"

}
local loganKarakterek = {

    LoganSoldier = "CreatureLoganSoldier",

    LoganSoldierElite = "CreatureLoganSoldierElite",

    LoganSoldierPistolier = "CreatureLoganSoldierPistolier",

    LoganSoldierGrenadier = "CreatureLoganSoldierGrenadier"

}
local hobbesKarakterek = {

    Hobbe = "CreatureHobbe",

    HobbeAmbusher = "CreatureHobbeAmbusher",

    HobbeAmbusherElite = "CreatureHobbeAmbusherElite",

    HobbeIndoorAmbusher = "CreatureHobbeIndoorAmbusher",

    HobbeIndoorAmbusherElite = "CreatureHobbeIndoorAmbusherElite",

    HobbeEliteSniper = "CreatureHobbeEliteSniper",

    HobbeElite = "CreatureHobbeElite",

    HobbeCaster = "CreatureHobbeCaster",

    HobbeEliteCaster = "CreatureHobbeEliteCaster",

    HobbeSkeleton = "CreatureHobbeSkeleton",

    HobbeEliteSkeleton = "CreatureHobbeEliteSkeleton",

    HobbeBossSkeleton = "CreatureHobbeBossSkeleton"

}
local hollowMenKarakterek = {

    HollowMan = "CreatureHollowMan",

    HollowManElite = "CreatureHollowManElite",

    HollowManRanged = "CreatureHollowManRanged",

    HollowManSummoner = "CreatureHollowManSummoner",

    HollowManSummonerElite = "CreatureHollowManSummonerElite",

    PrivateSimmons = "PrivateSimmons"

}
local wolvesKarakterek = {

    Wolf = "CreatureWolf",

    HollowWolf = "CreatureHollowWolf"

}
local balverineKarakterek = {

    Balverine = "CreatureBalverine",

    BalverineBlooded = "CreatureBalverineBlooded",

    BalverineSire = "CreatureBalverineSire"

}
local renegadeKarakterek = {

    RenegadeBasicMelee = "CreatureRenegadeBasicMelee",

    RenegadeBasicRanged = "CreatureRenegadeBasicRanged",

    RenegadeElite = "CreatureRenegadeElite",

    RenegadeSuperElite = "CreatureRenegadeSuperElite",

    RenegadeLeaderBossCaptainSaker = "CreatureRenegadeLeaderBossCaptainSaker",

    RenegadeLeader = "CreatureRenegadeLeader",

    RenegadeEliteLeader = "CreatureRenegadeEliteLeader",

    RenegadeLeaderBossCaptainSakerRuling = "CreatureRenegadeLeaderBossCaptainSakerRuling",

    RenegadeLeaderBossRuling = "CreatureRenegadeLeaderBossRuling"

}
local auroraKarakterek = {

    Dervish = "CreatureDervish",

    MinionMelee = "CreatureMinionMelee",

    Sentinel = "CreatureSentinel"

}
local extraKarakterek = {

    RoboMinion = "CreatureRoboMinion"

}
local f3Weapons = {

    Casanova = "ObjectInventoryLegendarySwordCasanova",

    MerchantsBodyguard = "ObjectInventoryLegendarySwordMerchantsBodyguard",

    MrStabby = "ObjectInventoryLegendarySwordMrStabby",

    Slimquick = "ObjectInventoryLegendarySwordSlimquick",

    MogoShafter = "ObjectInventoryLegendarySwordMogoShafter",

    PorkSword = "ObjectInventoryLegendarySwordPorkSword",

    AuroraShield = "ObjectInventoryLegendaryHammerAuroraShield",

    DragonboneHammer = "ObjectInventoryLegendaryHammerDragonboneHammer",

    Faerie = "ObjectInventoryLegendaryHammerFaerie",

    LunariumPounder = "ObjectInventoryLegendaryHammerLunariumPounder",

    MalletsMallet = "ObjectInventoryLegendaryHammerMalletsMallet",

    Trollblight = "ObjectInventoryLegendaryHammerTrollblight",

    DefenderRifle = "ObjectInventoryLegendaryRifleDefender",

    Facemelter = "ObjectInventoryLegendaryRifleFacemelter",

    HeroCompanion = "ObjectInventoryLegendaryRifleHeroCompanion",

    Scattershot = "ObjectInventoryLegendaryRifleScattershot",

    SwiftIrregular = "ObjectInventoryLegendaryRifleSwiftIrregular",

    SakerFlintlock = "ObjectInventoryLegendaryRifleSakerFlintlock",

    Barnumificator = "ObjectInventoryLegendaryPistolBarnumificator",

    Bonesmasher = "ObjectInventoryLegendaryPistolBonesmasher",

    DesertFury = "ObjectInventoryLegendaryPistolDesertFury",

    HolyVengeance = "ObjectInventoryLegendaryPistolHolyVengeance",

    MiriansMutilator = "ObjectInventoryLegendaryPistolMiriansMutilator",

    Perforator = "ObjectInventoryLegendaryPistolPerforator",

    BeadleCutlass = "ObjectInventoryLegendarySwordBeadleCutlass",

    Souldrinker = "ObjectInventoryLegendarySwordSouldrinker",

    Thunderblade = "ObjectInventoryLegendarySwordThunderblade",

    Fishknife = "ObjectInventoryLegendarySwordFishknife",

    Willmageddon = "ObjectInventoryLegendaryHammerWillmageddon",

    ScytheHammer = "ObjectInventoryLegendaryHammerScytheHammer",

    SorrowsFist = "ObjectInventoryLegendaryHammerSorrowsFist",

    AnwarGlory = "ObjectInventoryLegendaryHammerAnwarGlory",

    Twatter = "ObjectInventoryLegendaryHammerTwatter",

    ArkwrightFlintlock = "ObjectInventoryLegendaryRifleArkwrightFlintlock",

    SimmonsShotgun = "ObjectInventoryLegendaryRifleSimmonsShotgun",

    BriarsBlaster = "ObjectInventoryLegendaryPistolBriarsBlaster",

    IceMaiden = "ObjectInventoryLegendaryPistolIceMaiden",

    SailorGeriShooter = "ObjectInventoryLegendaryPistolSailorGeriShooter",

    AvoLamentation = "ObjectInventoryLegendarySwordAvoLamentation",

    JackHammer = "ObjectInventoryLegendaryHammerJackHammer",

    Tenderiser = "ObjectInventoryLegendaryHammerTenderiser",

    SkormJustice = "ObjectInventoryLegendaryRifleSkormJustice",

    Equaliser = "ObjectInventoryLegendaryRifleEqualiser",

    EthelbertBoner = "ObjectInventoryLegendaryRifleEthelbertBoner",

    Bloodcraver = "ObjectInventoryLegendaryPistolBloodcraver",

    Gnomewrecker = "ObjectInventoryLegendaryPistolGnomewrecker",

    SwingingSword = "ObjectInventoryLegendarySwordSwingingSword",

    Chickenbane = "ObjectInventoryLegendaryPistolChickenbane",

    Dragonstomper = "ObjectInventoryLegendaryPistolDragonstomper",

    Molynator = "ObjectInventoryLegendaryRifleMolynator",

    Channeler = "ObjectInventoryLegendarySwordChanneler",

    DonorKebab = "ObjectInventoryLegendarySwordDonorKebab",

    Inquisitor = "ObjectInventoryLegendarySwordInquisitor",

    BaronSlayer = "ObjectInventoryLegendarySwordBaronSlayer",

    Shardborne = "ObjectInventoryLegendarySwordShardborne",

    Thundaraga = "ObjectInventoryLegendarySwordThundaraga",

    Wolfsbane = "ObjectInventoryLegendarySwordWolfsbane",

    Absolver = "ObjectInventoryLegendaryHammerAbsolver",

    Champion = "ObjectInventoryLegendaryHammerChampion",

    WhaleHammer = "ObjectInventoryLegendaryHammerHammerOfTheWhale",

    MarksmanRifle = "ObjectInventoryLegendaryRifleMarksman"

}
local rustyWeapons = {

    LongSword = "ObjectInventory_L_LongSword_Rusty",

    Cleaver = "ObjectInventory_L_Cleaver_Rusty",

    Cutlass = "ObjectInventory_L_Cutlass_Rusty",

    Katana = "ObjectInventory_L_Katana_Rusty",

    Axe = "ObjectInventory_H_Axe_Rusty",

    Hammer = "ObjectInventory_H_Hammer_Rusty",

    Mace = "ObjectInventory_H_Mace_Rusty",

    PistolFlintlock = "ObjectInventoryPistol_Flintlock_Rusty",

    PistolClockwork = "ObjectInventoryPistol_Clockwork_Rusty",

    PistolTurret = "ObjectInventoryPistol_Turret_Rusty",

    RifleFlintlock = "ObjectInventoryRifle_Flintlock_Rusty",

    RifleClockwork = "ObjectInventoryRifle_Clockwork_Rusty",

    RifleBlunderbuss = "ObjectInventoryRifle_Blunderbuss_Rusty",

    RifleTurret = "ObjectInventoryRifle_Turret_Rusty",

    CrossbowLight = "ObjectInventoryCrossbow_Light_Rusty",

    CrossbowHeavy = "ObjectInventoryCrossbow_Heavy_Rusty",

    CrossbowRepeater = "ObjectInventoryCrossbow_Repeater_Rusty"

}
local ironWeapons = {

    LongSword = "ObjectInventory_L_LongSword_Iron",

    Cleaver = "ObjectInventory_L_Cleaver_Iron",

    Cutlass = "ObjectInventory_L_Cutlass_Iron",

    Katana = "ObjectInventory_L_Katana_Iron",

    Axe = "ObjectInventory_H_Axe_Iron",

    Hammer = "ObjectInventory_H_Hammer_Iron",

    Mace = "ObjectInventory_H_Mace_Iron",

    PistolFlintlock = "ObjectInventoryPistol_Flintlock_Iron",

    PistolClockwork = "ObjectInventoryPistol_Clockwork_Iron",

    PistolTurret = "ObjectInventoryPistol_Turret_Iron",

    RifleFlintlock = "ObjectInventoryRifle_Flintlock_Iron",

    RifleClockwork = "ObjectInventoryRifle_Clockwork_Iron",

    RifleBlunderbuss = "ObjectInventoryRifle_Blunderbuss_Iron",

    RifleTurret = "ObjectInventoryRifle_Turret_Iron",

    CrossbowLight = "ObjectInventoryCrossbow_Light_Iron",

    CrossbowHeavy = "ObjectInventoryCrossbow_Heavy_Iron",

    CrossbowRepeater = "ObjectInventoryCrossbow_Repeater_Iron"

}
local steelWeapons = {

    LongSword = "ObjectInventory_L_LongSword_Steel",

    Cleaver = "ObjectInventory_L_Cleaver_Steel",

    Cutlass = "ObjectInventory_L_Cutlass_Steel",

    Katana = "ObjectInventory_L_Katana_Steel",

    Axe = "ObjectInventory_H_Axe_Steel",

    Hammer = "ObjectInventory_H_Hammer_Steel",

    Mace = "ObjectInventory_H_Mace_Steel",

    PistolFlintlock = "ObjectInventoryPistol_Flintlock_Steel",

    PistolClockwork = "ObjectInventoryPistol_Clockwork_Steel",

    PistolTurret = "ObjectInventoryPistol_Turret_Steel",

    RifleFlintlock = "ObjectInventoryRifle_Flintlock_Steel",

    RifleClockwork = "ObjectInventoryRifle_Clockwork_Steel",

    RifleBlunderbuss = "ObjectInventoryRifle_Blunderbuss_Steel",

    RifleTurret = "ObjectInventoryRifle_Turret_Steel",

    CrossbowLight = "ObjectInventoryCrossbow_Light_Steel",

    CrossbowHeavy = "ObjectInventoryCrossbow_Heavy_Steel",

    CrossbowRepeater = "ObjectInventoryCrossbow_Repeater_Steel"

}
local masterWeapons = {

    LongSword = "ObjectInventory_L_LongSword_Master",

    Cleaver = "ObjectInventory_L_Cleaver_Master",

    Cutlass = "ObjectInventory_L_Cutlass_Master",

    Katana = "ObjectInventory_L_Katana_Master",

    Axe = "ObjectInventory_H_Axe_Master",

    Hammer = "ObjectInventory_H_Hammer_Master",

    Mace = "ObjectInventory_H_Mace_Master",

    PistolFlintlock = "ObjectInventoryPistol_Flintlock_Master",

    PistolClockwork = "ObjectInventoryPistol_Clockwork_Master",

    PistolTurret = "ObjectInventoryPistol_Turret_Master",

    RifleFlintlock = "ObjectInventoryRifle_Flintlock_Master",

    RifleClockwork = "ObjectInventoryRifle_Clockwork_Master",

    RifleBlunderbuss = "ObjectInventoryRifle_Blunderbuss_Master",

    RifleTurret = "ObjectInventoryRifle_Turret_Master",

    CrossbowLight = "ObjectInventoryCrossbow_Light_Master",

    CrossbowHeavy = "ObjectInventoryCrossbow_Heavy_Master",

    CrossbowRepeater = "ObjectInventoryCrossbow_Repeater_Master"

}
local specialWeapons = {

    LongswordSpartan = "ObjectInventory_L_Longsword_Spartan",

    LegendRifle = "ObjectInventory_Legend_Rifle",

    ChildSwordWooden = "ChildSwordWooden",

    ChildPistol = "ObjectInventoryPistol_Child",

    LongswordSuper = "ObjectInventory_L_Super"

}
local heroNem = {

    Ferfi = 'CreatureHero',

    No = 'CreatureHeroFemale'

}
local heroGauntlet = {

    JobbKesztyu = '', -- Kesztyű típusa, ha van (pl. "GauntletTypeA")

    BalKesztyu = ''  -- Kesztyű típusa, ha van (pl. "GauntletTypeB")

}
local primaryMeshes = {

    Auroran = 0, Crystal = 1, Evil1 = 2, Evil2 = 3, Good1 = 4,

    Good2 = 5, Intricate = 6, Organic = 7, Reaver = 8, Base = 9

}
local secondaryMeshes = {

    Auroran = 0, Spell = 1, Bone = 2, Royal = 3, Base = 4

}
local primaryColours = {

    MetallicRed = 0, Silver = 1, MetallicBlack = 2,

    MetallicGreen = 3, Steel = 4, Gold = 5,

    MetallicPurple = 6, Copper = 7, Bronze = 8, None = -1

}
local foregroundColours = {

    MetallicRed = 0, Silver = 1, MetallicBlack = 2,

    MetallicGreen = 3, Steel = 4, Gold = 5,

    MetallicPurple = 6, Copper = 7, Bronze = 8, None = -1

}
local particleEffects = {

    Lightning = 0, Fire = 1, Shadow = 2,

    Holy = 3, Blood = 4, Ethereal = 5,

    Golden = 6, Poison = 7, None = -1

}

-- [[ AKTÍV VÁLASZTÁSOK ]] --------------------------------------------------

-- Kesztyűk beállítása
Debug.SetHeroWearingGauntletOfType("", EHand.HAND_RIGHT) -- alapértelmezett, nincs kesztyű
Debug.SetHeroWearingGauntletOfType("", EHand.HAND_LEFT) -- alapértelmezett, nincs kesztyű

aktival("F3 Weapon", "Barnumificator", f3Weapons, Debug.GiveHeroWeapon)
aktival("Rusty Weapon", "RifleBlunderbuss", rustyWeapons, Debug.GiveHeroWeapon)

-- Morphing és effektek
aktival("Primary Mesh", "Reaver", primaryMeshes,
    function(v) Debug.SetPrimaryMesh(8) end)
aktival("Secondary Mesh", "Royal", secondaryMeshes,
    function(v) Debug.SetSecondaryMesh(3) end)
aktival("Primary Colour", "Gold", primaryColours,
    function(v) Debug.SetPrimaryColour(5) end)
aktival("Foreground Colour", "Copper", foregroundColours,
    function(v) Debug.SetForegroundColour(7) end)
aktival("Particle Effect", "Lightning", particleEffects,
    function(v) Debug.SetParticleEffect(0) end)
