-- CONFIGURÁCIÓ: Itt választhatsz kategóriát és entitásnevet



-- [[ NPC-k ]] ---------------------------------------------------------------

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

local valasztottNPC = "PageUnMasked"



-- [[ Soldiers – Albion ]] ----------------------------------------------------

local albionKarakterek = {

    Soldier = "CreatureSoldier",

    SoldierElite = "CreatureSoldierElite"

}

local valasztottAlbion = "SoldierElite"



-- [[ Soldiers – Logan ]] -----------------------------------------------------

local loganKarakterek = {

    LoganSoldier = "CreatureLoganSoldier",

    LoganSoldierElite = "CreatureLoganSoldierElite",

    LoganSoldierPistolier = "CreatureLoganSoldierPistolier",

    LoganSoldierGrenadier = "CreatureLoganSoldierGrenadier"

}

local valasztottLogan = "LoganSoldierGrenadier"



-- [[ Monsters – Hobbes ]] ---------------------------------------------------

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

local valasztottHobbe = "HobbeAmbusherElite"



-- [[ Monsters – Hollow Men ]] -----------------------------------------------

local hollowMenKarakterek = {

    HollowMan = "CreatureHollowMan",

    HollowManElite = "CreatureHollowManElite",

    HollowManRanged = "CreatureHollowManRanged",

    HollowManSummoner = "CreatureHollowManSummoner",

    HollowManSummonerElite = "CreatureHollowManSummonerElite",

    PrivateSimmons = "PrivateSimmons"

}

local valasztottHollow = "HollowManSummonerElite"



-- [[ Monsters – Wolves ]] ----------------------------------------------------

local wolvesKarakterek = {

    Wolf = "CreatureWolf",

    HollowWolf = "CreatureHollowWolf"

}

local valasztottWolf = "Wolf"



-- [[ Monsters – Balverines ]] -----------------------------------------------

local balverineKarakterek = {

    Balverine = "CreatureBalverine",

    BalverineBlooded = "CreatureBalverineBlooded",

    BalverineSire = "CreatureBalverineSire"

}

local valasztottBalverine = "BalverineBlooded"



-- [[ Monsters – Renegades ]] -------------------------------------------------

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

local valasztottRenegade = "RenegadeSuperElite"



-- [[ Monsters – Aurora ]] ----------------------------------------------------

local auroraKarakterek = {

    Dervish = "CreatureDervish",

    MinionMelee = "CreatureMinionMelee",

    Sentinel = "CreatureSentinel"

}

local valasztottAurora = "Sentinel"



-- [[ Monsters – Extra ]] -----------------------------------------------------

local extraKarakterek = {

    RoboMinion = "CreatureRoboMinion"

}

local valasztottExtra = "RoboMinion"



-- [[ Weapons – Fable 3 Legendary ]] ------------------------------------------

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

local valasztottF3Weapon = "Scattershot"



-- [[ Weapons – Rusty ]] ------------------------------------------------------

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

local valasztottRusty = "CrossbowHeavy"



-- [[ Weapons – Iron ]] -------------------------------------------------------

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

local valasztottIron = "Katana"



-- [[ Weapons – Steel ]] ------------------------------------------------------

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

local valasztottSteel = "Hammer"



-- [[ Weapons – Master ]] -----------------------------------------------------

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

local valasztottMaster = "RifleTurret"



-- [[ Weapons – Legendary / Special ]] ----------------------------------------

local specialWeapons = {

    LongswordSpartan = "ObjectInventory_L_Longsword_Spartan",

    LegendRifle = "ObjectInventory_Legend_Rifle",

    ChildSwordWooden = "ChildSwordWooden",

    ChildPistol = "ObjectInventoryPistol_Child",

    LongswordSuper = "ObjectInventory_L_Super"

}

local valasztottSpecial = "LegendRifle"



---



-- [[ Hero - Nem és Kesztyű ]] ------------------------------------------------

local heroNem = {

    Ferfi = 'CreatureHero',

    No = 'CreatureHeroFemale'

}

local valasztottHeroNem = "Ferfi" -- Válaszd ki: "Ferfi" vagy "No"



local heroGauntlet = {

    JobbKesztyu = '', -- Kesztyű típusa, ha van (pl. "GauntletTypeA")

    BalKesztyu = ''  -- Kesztyű típusa, ha van (pl. "GauntletTypeB")

}

-- Ha nincs kesztyű, hagyd üresen a stringet, vagy adj meg egy érvényes kesztyű azonosítót

local valasztottJobbKesztyu = "" 

local valasztottBalKesztyu = ""



-- [[ Weapon Morphing & Effects ]] --------------------------------------------

local primaryMeshes = {

    Auroran = 0, Crystal = 1, Evil1 = 2, Evil2 = 3, Good1 = 4,

    Good2 = 5, Intricate = 6, Organic = 7, Reaver = 8, Base = 9

}

local valasztottPrimaryMesh = "Reaver"



local secondaryMeshes = {

    Auroran = 0, Spell = 1, Bone = 2, Royal = 3, Base = 4

}

local valasztottSecondaryMesh = "Royal"



local primaryColours = {

    MetallicRed = 0, Silver = 1, MetallicBlack = 2,

    MetallicGreen = 3, Steel = 4, Gold = 5,

    MetallicPurple = 6, Copper = 7, Bronze = 8, None = -1

}

local valasztottPrimaryColour = "Gold"



local foregroundColours = {

    MetallicRed = 0, Silver = 1, MetallicBlack = 2,

    MetallicGreen = 3, Steel = 4, Gold = 5,

    MetallicPurple = 6, Copper = 7, Bronze = 8, None = -1

}

local valasztottForeground = "Copper"



local particleEffects = {

    Lightning = 0, Fire = 1, Shadow = 2,

    Holy = 3, Blood = 4, Ethereal = 5,

    Golden = 6, Poison = 7, None = -1

}

local valasztottParticle = "Lightning"



-- [[ EGYSÉGES aktiválási függvény ]] ------------------------------------------

function aktival(kategoria, nev, lista, aktFuggv)

    if lista and lista[nev] then

        print(string.format("[%s] Aktivált: %s", kategoria, nev))

        aktFuggv(lista[nev])

    else

        print(string.format("[%s] Hibás név vagy hiányzó lista: %s", kategoria, nev))

    end

end



---



-- [[ FUTTATÁS ]] -------------------------------------------------------------

-- Karakter aktiválása: Válassz egyet a lentiek közül, a többit kommentezd ki!

-- aktival("NPC", valasztottNPC, npcKarakterek, Debug.ChangePlayerEntity)

-- aktival("Albion", valasztottAlbion, albionKarakterek, Debug.ChangePlayerEntity)

-- aktival("Logan", valasztottLogan, loganKarakterek, Debug.ChangePlayerEntity)

aktival("Hobbe", valasztottHobbe, hobbesKarakterek, Debug.ChangePlayerEntity) -- Ez az egy lesz aktív

-- aktival("Hollow Man", valasztottHollow, hollowMenKarakterek, Debug.ChangePlayerEntity)

-- aktival("Wolf", valasztottWolf, wolvesKarakterek, Debug.ChangePlayerEntity)

-- aktival("Balverine", valasztottBalverine, balverineKarakterek, Debug.ChangePlayerEntity)

-- aktival("Renegade", valasztottRenegade, renegadeKarakterek, Debug.ChangePlayerEntity)

-- aktival("Aurora", valasztottAurora, auroraKarakterek, Debug.ChangePlayerEntity)

-- aktival("Extra", valasztottExtra, extraKarakterek, Debug.ChangePlayerEntity)



-- Fegyver aktiválása: Válassz egyet a lentiek közül, a többit kommentezd ki!

aktival("F3 Weapon", valasztottF3Weapon, f3Weapons, Debug.GiveHeroWeapon) -- Ez az egy lesz aktív

-- aktival("Rusty Weapon", valasztottRusty, rustyWeapons, Debug.GiveHeroWeapon)

-- aktival("Iron Weapon", valasztottIron, ironWeapons, Debug.GiveHeroWeapon)

-- aktival("Steel Weapon", valasztottSteel, steelWeapons, Debug.GiveHeroWeapon)

-- aktival("Master Weapon", valasztottMaster, masterWeapons, Debug.GiveHeroWeapon)

-- aktival("Special Weapon", valasztottSpecial, specialWeapons, Debug.GiveHeroWeapon)



---



-- Hős nemének beállítása (ez mindig lefut, függetlenül a karakter választástól)

aktival("Hős Nem", valasztottHeroNem, heroNem, Debug.ChangePlayerEntity)



-- Kesztyűk beállítása (ez is mindig lefut)

if valasztottJobbKesztyu ~= nil then

    print(string.format("[Kesztyű] Jobb kéz kesztyű: %s", valasztottJobbKesztyu == "" and "Nincs" or valasztottJobbKesztyu))

    Debug.SetHeroWearingGauntletOfType(valasztottJobbKesztyu, EHand.HAND_RIGHT)

end



if valasztottBalKesztyu ~= nil then

    print(string.format("[Kesztyű] Bal kéz kesztyű: %s", valasztottBalKesztyu == "" and "Nincs" or valasztottBalKesztyu))

    Debug.SetHeroWearingGauntletOfType(valasztottBalKesztyu, EHand.HAND_LEFT)

end



-- Morphing és effektek (ezek is mindig lefutnak)

aktival("Primary Mesh", valasztottPrimaryMesh, primaryMeshes,

    function(v) Debug.SetPrimaryMesh(v) end)

aktival("Secondary Mesh", valasztottSecondaryMesh, secondaryMeshes,

    function(v) Debug.SetSecondaryMesh(v) end)

aktival("Primary Colour", valasztottPrimaryColour, primaryColours,

    function(v) Debug.SetPrimaryColour(v) end)

aktival("Foreground Colour", valasztottForeground, foregroundColours,

    function(v) Debug.SetForegroundColour(v) end)

aktival("Particle Effect", valasztottParticle, particleEffects,
    function(v) Debug.SetParticleEffect(v) end) 