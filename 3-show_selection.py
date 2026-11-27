service <- 0
show <- 0
selection <- 0

REPEAT UNTIL((service > 0) AND (service < 4))
{
    DISPLAY("Choose a streaming service:")
    DISPLAY("1. Netflix")
    DISPLAY("2. Crunchyroll")
    DISPLAY("3. YouTube")
    service <- INPUT()
}

IF(service = 1)
{
    REPEAT UNTIL((show > 10) AND (show < 14))
    {
        DISPLAY("Choose a show:")
        DISPLAY("11. Jujutsu Kaisen")
        DISPLAY("12. Demon Slayer: Kimetsu no Yaiba")
        DISPLAY("13. Sakamoto Days")
        show <- INPUT()
    }
}
ELSE
{
    IF(service = 2)
    {
        REPEAT UNTIL((show > 20) AND (show < 24))
        {
            DISPLAY("Choose a show:")
            DISPLAY("21. One Piece")
            DISPLAY("22. Frieren")
            DISPLAY("23. Spy x Family")
            show <- INPUT()
        }
    }
    ELSE
    {
        REPEAT UNTIL((show > 30) AND (show < 32))
        {
            DISPLAY("Choose a show:")
            DISPLAY("31. Chainsaw Man")
            show <- INPUT()
        }
    }
}

IF(show = 11)
{
    REPEAT UNTIL((selection > 0) AND (selection < 6))
    {
        DISPLAY("Choose a season:")
        DISPLAY("1. Season 1")
        DISPLAY("2. JJK 0 - Movie")
        DISPLAY("3. Hidden Inventory - Movie")
        DISPLAY("4. Season 2 (Hidden Inventory + Shibuya Incident)")
        DISPLAY("5. Season 3 (Culling Game Part 1)")
        selection <- INPUT()
    }
}
ELSE
{
    IF(show = 12)
    {
        REPEAT UNTIL((selection > 0) AND (selection < 7))
        {
            DISPLAY("Choose a season:")
            DISPLAY("1. Season 1")
            DISPLAY("2. Mugen Train - Movie")
            DISPLAY("3. Season 2 - Entertainment District")
            DISPLAY("4. Season 3 - Swordsmith Village")
            DISPLAY("5. Season 4 - Hashira Training")
            DISPLAY("6. Infinity Castle Part 1 - Movie")
            selection <- INPUT()
        }
    }
    ELSE
    {
        IF(show = 13)
        {
            REPEAT UNTIL((selection > 0) AND (selection < 3))
            {
                DISPLAY("Choose a season:")
                DISPLAY("1. Season 1 Part 1")
                DISPLAY("2. Season 1 Part 2")
                selection <- INPUT()
            }
        }
        ELSE
        {
            IF(show = 21)
            {
                REPEAT UNTIL((selection > 0) AND (selection < 1181))
                {
                    DISPLAY("Choose an episode (1-1180):")
                    selection <- INPUT()
                }
            }
            ELSE
            {
                IF(show = 22)
                {
                    REPEAT UNTIL((selection > 0) AND (selection < 3))
                    {
                        DISPLAY("Choose a season:")
                        DISPLAY("1. Season 1")
                        DISPLAY("2. Season 2")
                        selection <- INPUT()
                    }
                }
                ELSE
                {
                    IF(show = 23)
                    {
                        REPEAT UNTIL((selection > 0) AND (selection < 6))
                        {
                            DISPLAY("Choose a season:")
                            DISPLAY("1. Season 1 Part 1")
                            DISPLAY("2. Season 1 Part 2")
                            DISPLAY("3. Season 2")
                            DISPLAY("4. Code White - Movie")
                            DISPLAY("5. Season 3")
                            selection <- INPUT()
                        }
                    }
                    ELSE
                    {
                        REPEAT UNTIL((selection > 0) AND (selection < 3))
                        {
                            DISPLAY("Choose a season:")
                            DISPLAY("1. Season 1")
                            DISPLAY("2. Reze Arc - Movie")
                            selection <- INPUT()
                        }
                    }
                }
            }
        }
    }
}

DISPLAY("Now showing your selected anime and episode."
