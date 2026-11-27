ui <- 0
n <- 0
biryani <- 0

REPEAT UNTIL(ui > 0)
{
    REPEAT UNTIL(ui < 4)
    {
        DISPLAY("Chose a streaming service:")
        DISPLAY("1. Netflix")
        DISPLAY("2. Crunchyroll")
        DISPLAY("3. YouTube")
        ui <- INPUT()
    }
}


IF(ui = 1)
{
    REPEAT UNTIL(n > 10)
    {
        REPEAT UNTIL(n < 14)
        {
            DISPLAY("Choose an show: ")
            DISPLAY("11. Jujutsu Kaisen")
            DISPLAY("12. Demon Slayer: Kimetsu no Yaiba")
            DISPLAY("13. Sakamoto Days")
            n <- INPUT()
        }
    }
}
ELSE
{
    IF(ui = 2)
    {
        REPEAT UNTIL(n > 20)
        {
            REPEAT UNTIL(n < 24)
            {
                DISPLAY("Choose a show: ")
                DISPLAY("21. One Piece")
                DISPLAY("22. Frieren")
                DISPLAY("23. Spy x Family")
                n <- INPUT()
            }
        }
    }
    ELSE
    {
        REPEAT UNTIL(n > 30)
        {
            REPEAT UNTIL(n < 32)
            {
                DISPLAY("Chose a show: ")
                DISPLAY("31. Chainsaw Man")
                n <- INPUT()
            }
        }
    }
}

IF(n = 11)
{
    REPEAT UNTIL(biryani > 0)
    {
        REPEAT UNTIL(biryani < 6)
        {
            DISPLAY("Chose a season")
            DISPLAY("1. Season 1")
            DISPLAY("2. JJK 0 - Movie")
            DISPLAY("3. Hidden Inventory - Movie")
            DISPLAY("4. Season 2 (Hidden Inventory + Shibuya Incident)")
            DISPLAY("5. Season 3 (Culling Game Part 1)")
            biryani <- INPUT()
        }
    }
}
ELSE
{
    IF(n = 12)
    {
        REPEAT UNTIL(biryani > 0)
        {
            REPEAT UNTIL(biryani < 7)
            DISPLAY("Chose a season")
            DISPLAY("1. Season 1")
            DISPLAY("2. Mugen Train - Movie")
            DISPLAY("3. Season 2 - Entertainment District")
            DISPLAY("4. Season 3 - Swordsmith Village")
            DISPLAY("5. Season 4 - Hashira Training")
            DISPLAY("6. Infinity Castle Part 1 - Movie")
            biryani <- INPUT()
        }
    }
    ELSE
    {
        IF(n = 13)
        {
            REPEAT UNTIL(biryani > 0)
            {
                REPEAT UNTIL(biryani < 3)
                {
                    DISPLAY("Chose a season")
                    DISPLAY("1. Season 1 Part 1")
                    DISPLAY("2. Season 1 Part 2")
                    biryani <- INPUT()
                }
            }
        }
        ELSE
        {
            IF(n = 21)
            {
                REPEAT UNTIL(biryani > 0)
                {
                    REPEAT UNTIL(biryani < 1181)
                    {
                        DISPLAY("Chose an episode (1-1180)")
                        biryani <- INPUT()
                    }
                }
            }
            ELSE
            {
                IF(n = 22)
                {
                    REPEAT UNTIL(biryani > 0)
                    {
                        REPEAT UNTIL(biryani < 3)
                        {
                            DISPLAY("Chose a season")
                            DISPLAY("1. Season 1")
                            DISPLAY("2. Season 2")
                            biryani <- INPUT()
                        }
                    }
                }
                ELSE
                {
                    IF(n = 23)
                    {
                        REPEAT UNTIL(biryani > 0)
                        {
                            REPEAT UNTIL(biryani < 5)
                            {
                                DISPLAY("Chose a season")
                                DISPLAY("1. Season 1 Part 1")
                                DISPLAY("2. Season 1 Part 2")
                                DISPLAY("3. Season 2")
                                DISPLAY("4. Code White - Movie")
                                DISPLAY("5. Season 3")
                                biryani <- INPUT()
                            }
                        }
                    }
                    ELSE
                    {
                        REPEAT UNTIL(biryani > 0)
                        {
                            REPEAT UNTIL(biryani > 3)
                            {
                                DISPLAY("Chose a season")
                                DISPLAY("1. Season 1")
                                DISPLAY("2. Reze Arc - Movie")
                                biryani <- INPUT()
                            }
                        }
                    }
                }
            }
        }
    }
}

DISPLAY("Now showing your selected anime and episode.")
