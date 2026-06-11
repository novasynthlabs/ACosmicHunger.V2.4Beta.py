import random
import time

def slow_print(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def combat(enemy_name, enemy_hp, enemy_attack, player_attack):
    global player_hp, grenade_count, antimatter_grenades, has_shoulder_blaster, turns

    while player_hp > 0 and enemy_hp > 0:
        print(f"\n--- Your Turn vs {enemy_name} ---")
        print("1. Attack")
        print("2. Defend")
        if grenade_count > 0:
            print("3. Use Matter Displacement Grenade")
        if antimatter_grenades > 0:
            print("4. Use Antimatter Grenade")
        if has_shoulder_blaster:
            print("5. Use Shoulder Blaster (Very Powerful)")
        if turns >= 5:
            print("6. Fire Charged Rail Shot")

        choice = input("What do you do? ").strip()
        defended = False
        turns += 1

        if choice == "1":
            print("You fire your Rail Rifle!")
            enemy_hp -= player_attack
            print(f"The {enemy_name} takes {player_attack} damage. HP left: {max(0, enemy_hp)}")

        elif choice == "2":
            print("You take a defensive stance.")
            defended = True

        elif choice == "3" and grenade_count > 0:
            print("You throw a Matter Displacement Grenade!")
            enemy_hp -= 190
            grenade_count -= 1
            print(f"The grenade explodes! The {enemy_name} takes 190 damage. HP left: {max(0, enemy_hp)}")
            print(f"Grenades remaining: {grenade_count}")

        elif choice == "4" and antimatter_grenades > 0:
            print("You throw an Antimatter Grenade!")
            enemy_hp -= 350          # ← Changed to 350 as you requested
            antimatter_grenades -= 1
            print(f"The Antimatter Grenade hits hard! {enemy_name} takes 350 damage. HP left: {max(0, enemy_hp)}")

        elif choice == "5" and has_shoulder_blaster:
            print("You fire the Shoulder Blaster!")
            enemy_hp -= 400
            has_shoulder_blaster = False
            print("The Shoulder Blaster hits extremely hard! and delivers 400 damage!")

        elif choice == "6" and turns >= 5:     # ← Fixed condition
            print("You fire a charged shot!")
            enemy_hp -= 250
            player_hp -= int(player_hp * 0.05)
            print("The kickback burns through your body taking 15hp, the enemy takes 250 damage!...")
            turns = 0

        else:
            print("Invalid choice. You hesitate...")
            continue

        if enemy_hp <= 0:
            break

        print(f"\nThe {enemy_name} attacks!")
        damage = enemy_attack
        if defended:
            damage //= 2
            print("Your defense reduces the damage!")
        player_hp -= damage
        print(f"You take {damage} damage. Your HP: {max(0, player_hp)}")

    return player_hp > 0

def main():
    global player_hp, player_attack, grenade_count, antimatter_grenades, has_shoulder_blaster, turns

    slow_print("==# 🔬 v2.4 Beta #==")
    slow_print("=== A Cosmic Hunger: Locus Killer ===")
    slow_print("You are Colonel Alissa Aislá Nóvan, of The Special Protectorate Augmented Marines, The year is 125.078 A.S.U.")
    slow_print("(After Solar Unity)")
    slow_print("You are in the middle of a planet-wide battle on Earth, The Planet is under seige of trillions of the cosmic horror known as The Locus... This is Humanities last stand, Directorate, Protectorate and even Dominion forces stand as one... on the world they all came from... You must survive at all cost!")
    slow_print("LOCUS WAVE INCOMING!\n")

    player_hp = 1300
    player_attack = 35
    grenade_count = 3
    antimatter_grenades = 4
    has_shoulder_blaster = False
    turns = 0

    slow_print(f"Alissa, you have {player_hp} HP and {player_attack} attack power with your rail rifle, {grenade_count} Matter Displacement, Grenades and {antimatter_grenades} Antimatter Grenades, you wont get more the of the antimatter nades! use them sparingly...\n")

    # First Enemy
    slow_print("Thick black smoke rolls across the broken battlefield.")
    slow_print("The planets atmosphere is gone, and you can hear the rumbling of an approaching Locus attack wave! the sound of gunfire and horrors echo all around.")
    slow_print("A Locus Combat Bio Form slowly walks through the haze, its limbs twitching, skin boiling and festering, a horriffic abomination a perpetuator fine-tuned over 11 billion years.\n")

    slow_print("You have a moment before it fully locks onto you.")
    print("How do you approach?")
    print("1. Charge in aggressively")
    print("2. Stay defensive and watch its movements")
    print("3. Try to flank it quietly")

    approach = input("\nWhat do you do? (1/2/3): ").strip()
    turns += 1

    enemy_hp = 320  # Reset for first enemy

    if approach == "1":
        slow_print("\nYou surge forward aggressively!")
        slow_print("The creature reacts violently and lands a heavy blow on you!")
        player_hp -= 50
        print(f"You take 60 damage. HP: {max(0, player_hp)}")
    elif approach == "2":
        slow_print("\nYou hold position carefully...")
        if random.randint(1, 2) == 1:
            slow_print("You find an opening and land a heavy strike before it reacts!")
            enemy_hp -= 100
            print(f"The Locus Combat Bio Form takes 80 damage from your opening attack!")
        else:
            slow_print("The creature notices you and attacks first!")
            player_hp -= 45
            print(f"You take 45 damage. HP: {max(0, player_hp)}")
    elif approach == "3":
        slow_print("\nYou move low and try to flank it...")
        slow_print("You find 1 extra Matter Displacement Grenade while flanking!")
        grenade_count += 1
        slow_print("The monster lunges but misses as you circle around it!")
    else:
        slow_print("\nYou hesitate, then ready your weapon.")

    slow_print("\nThe Locus Combat Bio Form screeches and lunges, the sound it makes from hell itself!\n")

    if not combat("Locus Combat Bio Form", enemy_hp, 40, player_attack):
        print("\nYou have been overwhelmed... Thats not how the book goes Silly! haha")
        restart = input("Type 'restart' to try again: ").lower()
        if restart == "restart":
            main()
        return

    slow_print("\nYou destroyed the Locus Combat Bio Form!")
        # Radio message + grenade pickup
    slow_print("\nA radio crackles to life:")
    slow_print('"Alissa, you have a Cyton Locus Hybrid rushing to you!"')

    slow_print("\nYou spot two Matter Displacement Grenades nearby.")
    choice = input("Do you pick them up? (yes/no): ").lower().strip()

    if choice == "yes":
        slow_print("You grab the grenades.")
        grenade_count += 3
        slow_print("The Hybrid lunges and hits you!")
        player_hp -= 35
        print(f"You take 35 damage. HP: {max(0, player_hp)}")
    else:
        slow_print("You ignore them and stay focused.")
        slow_print("The Hybrid lunges but misses!")

    # Second Enemy - Cyton Locus Hybrid
    slow_print("\nA horrific roaring squeal that almost sounds human echoes through the smoke.")
    slow_print("A Cyton Locus Hybrid crashes through a burning tank.")
    slow_print("It stands nine feet tall, resembling something almost human, only uncanny and hybridized with Locus and human DNA, its body a bulky uneven mass, with two oddly arranged faces that are human like, their expression, eternal suffering...\n")

    if grenade_count > 0:
        slow_print("The hybrid slams into you!")
        player_hp -= 35
    else:
        slow_print("The hybrid lunges but you avoid the worst of it.")

    if not combat("Cyton Locus Hybrid", 460, 40, player_attack):
        print("\nYou die horrifically! That is not how the book goes!")
        restart = input("Type 'restart' to try again: ").lower()
        if restart == "restart":
            main()
        return

    slow_print("\nYou destroyed the Cyton Locus Hybrid!")

                # Drop Pod event
    slow_print("\nA Locust drop pod crashes down nearby!")
    slow_print("From the wreckage emerge two Crawlers... and something much larger behind them.")

    if turns >= 5:
        slow_print("\nYour Rail Rifle is charged and ready.")
        pod_choice = input("Use your charged shot on the drop pod? (yes/no): ").lower().strip()
        turns += 1

        if pod_choice == "yes":
            slow_print("\nYou fire a devastating charged shot straight into the pod!")
            slow_print("The explosion rips through the emerging creatures before they can fully deploy.")
            slow_print("You skip the worst of the swarm but the massive Harvester still advances.")
            player_hp -= 15
            print(f"The kickback hits you for 15 damage. HP: {max(0, player_hp)}")
            turns = 0
        else:
            slow_print("\nYou hold your fire. One of the Crawlers lunges at you!")
            # Fight one Crawler if they say no
            if not combat("Crawler", 200, 35, player_attack):
                print("\nYou have been overwhelmed...")
                restart = input("Type 'restart' to try again: ").lower()
                if restart == "restart":
                    main()
                return
            slow_print("\nYou destroyed the Crawler, but the massive Harvester still advances.")
    else:
        slow_print("\nYou brace yourself as the creatures pour out.")
        # Fight one Crawler if not charged
        if not combat("Crawler", 200, 35, player_attack):
            print("\nYou have been overwhelmed...")
            restart = input("Type 'restart' to try again: ").lower()
            if restart == "restart":
                main()
            return
        slow_print("\nYou destroyed the Crawler, but the massive Harvester still advances.")

    # Reward after drop pod
    slow_print("\nYou find a Shoulder Blaster and a health injector among the wreckage.")
    has_shoulder_blaster = True
    player_hp += 400
    print(f"You inject the health booster. HP is now {player_hp}!")

    # First Harvester Fight
    slow_print("\nThe massive Harvester Drone emerges, towering over the wreckage, the beast is massive. It's face round parasitic opening with massive tentacles lashing about and profusely, drooling acidic substances it's armour torso, supported by massive arched legs on either side, dragging behind it a reproduction sack with hundreds of eggs for future harvesters. It's not the first time you have faced one of these, but it's horror sticks with you.")

    if not combat("Harvester Drone", 1000, 55, player_attack):
        print("\nYou have been overwhelmed and die, thats now how the book goes silly lol")
        restart = input("Type 'restart' to try again: ").lower()
        if restart == "restart":
            main()
        return

    slow_print("\nYou destroyed the Harvester Drone!")
        # Radio call after first Harvester
    slow_print("\nA radio crackles urgently in your helmet:")
    slow_print('"Colonel Novan, priority override. Report immediately to Sub-Level Twelve, Section Nine.')
    slow_print('You’ve been selected for the hypercore insertion team."')

    slow_print('\nYou key your comm.')
    slow_print('"Command, confirm. You’re pulling me off the line?"')

    slow_print('\nThe voice replies:')
    slow_print('"Operation Unstoppable Omega is activated, Colonel. Hypercore manual overload.')
    slow_print('We’re going to deny them the planet. Twelve kilometres down. You know why."')

        # Acidic Artillery event (two explosions)
    slow_print("\nAs you make your way toward the elevator, acidic artillery begins raining down around you!")

    # First explosion
    slow_print("\nA shell explodes nearby!")
    if random.random() < 0.4:  # 40% chance to get hit on first explosion
        slow_print("You get caught in the blast!")
        player_hp -= 90
        print(f"You take 90 damage. HP: {max(0, player_hp)}")
    else:
        slow_print("You quickly dodge to the side and avoid the worst of it.")

    # Second explosion
    slow_print("\nAnother shell comes screaming down!")
    if random.random() < 0.4:  # 40% chance to get hit on second explosion
        slow_print("The explosion catches you off guard!")
        player_hp -= 90
        print(f"You take 90 damage. HP: {max(0, player_hp)}")
    else:
        slow_print("You manage to dive out of the way just in time.")

    # Elevator
    slow_print("\nYou reach the elevator shaft and quickly get inside.")
    slow_print("As the elevator descends, you find two more Matter Displacement Grenades.")
    grenade_count += 3
    print(f"Grenades remaining: {grenade_count}")

    # Meet the other Marines
    slow_print("\nWhen the elevator doors open, you’re met by a small group of Protectorate Marines.")
    slow_print('"We’ll cover you, Colonel! Suppressive fire on my mark!"')
    slow_print("The marines take position and begin laying down covering fire whenever you’re not attacking.")
    
                # Tunnel Section
    slow_print("\nYou push forward into the dark tunnels with the other marines.")
    slow_print("The air is thick with smoke and the distant sound of screeching.")

    # Marines give powerful health injector
    slow_print("\nOne of the marines hands you a powerful health injector.")
    player_hp += 780
    print(f"You inject it. HP is now {player_hp}!")

    # Define tunnel enemies (Titan is always last)
    tunnel_enemies = [
        ("Locus Combat Bio Form", 300, 35),
        ("Cyton Locus", 455, 45),
        ("Cyton Locus", 435, 45),
        ("Locus Flying Grappler", 330, 30),
        ("Crawler", 180, 25),
        ("Crawler", 180, 25),
        ("Titan", 2635, 90)
    ]

    random.shuffle(tunnel_enemies[:-1])  # Shuffle everything except Titan

    marines_alive = True
    tunnel_fight_count = 0
    fuel_barrel_used = False   # ← One-time event flag

    for enemy in tunnel_enemies:
        enemy_name, enemy_hp, enemy_attack = enemy
        tunnel_fight_count += 1

        # Halfway reward (after 3 fights)
        if tunnel_fight_count == 4:
            slow_print("\nYou find another health injector among the fallen marines.")
            player_hp += 555
            print(f"You inject it. HP is now {player_hp}!")

        slow_print(f"\nA {enemy_name} appears!")

        # Give Shoulder Blaster when Titan appears
        if enemy_name == "Titan" and not has_shoulder_blaster:
            slow_print("\nAmong the wreckage you find a Shoulder Blaster with two shots.")
            has_shoulder_blaster = True

        # Fuel barrel - one time event for Crawlers only
        if enemy_name == "Crawler" and not fuel_barrel_used and random.random() < 0.5:
            fuel_barrel_used = True
            slow_print("You spot a leaking fuel barrel nearby!")
            if input("Shoot the barrel? (yes/no): ").lower().strip() == "yes":
                if random.random() < 0.5:
                    slow_print("The barrel explodes and kills both Crawlers instantly!")
                    continue
                else:
                    slow_print("The barrel explodes and kills one Crawler!")
                    enemy_hp = 0

        # Marine support damage boost
        support_bonus = 45 if marines_alive else 0

        if not combat(enemy_name, enemy_hp, enemy_attack, player_attack + support_bonus):
            print("\nYou have been overwhelmed, you were so close!...")
            restart = input("Type 'restart' to try again: ").lower()
            if restart == "restart":
                main()
            return

        # Titan kills marines at ~1000 HP
        if enemy_name == "Titan" and enemy_hp <= 1000 and marines_alive:
            slow_print("\nThe Titan lets out a furious roar and lashes out, killing the supporting marines!")
            slow_print("You're now on your own.")
            marines_alive = False

    slow_print("\nYou defeated the Titan!")
    
        # After Titan is defeated
    slow_print("\nYou catch your breath as the Titan collapses.")
    slow_print("Behind you, the tunnels erupt with horrific screeching — the horde is coming fast.")

    slow_print("\nYou sprint toward the massive blast doors of the Hypercore chamber.")
    slow_print("Your heart is pounding. The echoes of the monsters are getting louder with every second.")

    # 3-Digit Access Code Mini-Game with Hints (8 attempts)
    code = "472"          # ← Change this if you want a different code
    attempts = 8
    correct = False

    slow_print("\nA glowing keypad appears on the blast door. You have 8 attempts to crack the 3-digit code.")
    slow_print("After each guess, you’ll be told how many digits are correct and in the right position.")

    for attempt in range(1, attempts + 1):
        slow_print(f"\nAttempt {attempt} of {attempts}")
        guess = input("Enter 3-digit code: ").strip()

        if len(guess) != 3 or not guess.isdigit():
            slow_print("Please enter exactly 3 digits.")
            continue

        if guess == code:
            correct = True
            break

        # Give hints
        correct_position = 0
        wrong_position = 0

        for i in range(3):
            if guess[i] == code[i]:
                correct_position += 1
            elif guess[i] in code:
                wrong_position += 1

        slow_print(f"Correct digits in right position: {correct_position}")
        slow_print(f"Correct digits in wrong position: {wrong_position}")

        if attempt < attempts:
            slow_print("The echoes behind you are getting louder. Your hands are shaking.")

    if correct:
        slow_print("\nAccess Granted. The blast doors hiss open.")
        slow_print("You slip inside just as the first creatures slam against the Blast doors.")
        slow_print("The heavy doors seal shut behind you with a deep metallic thud.")

        # Final Closing Scene + Audiobook Plug
        slow_print("\nThe air inside the Hypercore chamber is cold and stale, you are increasingly overwhelmed with every step you take towards the hyper core switch, memories of all you lost in your life flood, your holding back your tears.")
        slow_print("You can hear the Locus forms bashing violently against the blast doors outside.")
        slow_print("Your hands move on instinct. You activate the emergency force field, it energizes with a golden glow.")

        slow_print("\nThe creatures explode through the blast doors in a flood of thousands... they scream as they burn away against the shimmering barrier, gore and liquified bio waste accumulating at astonishing rates as they burn against the shield... the room outside of the energy barrier flooding with biological matter, a rising disgusting horrible soup....")
        slow_print("All your life... has been nothing but war, the locus took everything, your husband, daughter, your home world of Fre'Zan... humanities 40 trillion souls across the orion sparr of the Galaxy... everyone you ever knew.. the visions the Creena gave you, the impossible burden to save everyone, all the suffering and loss.... everything has led to this single moment.")
        slow_print("BUT YOU MUST listen to my audio book to find out how it all truly plays out and ends!")

        slow_print("\nThank you for playing A Cosmic Hunger: Locus Killer v2.4Beta.")

        slow_print("\nThis game is based on the audiobook series \"A Cosmic Hunger\" — the first book")
        slow_print("in a planned trilogy following Alissa Nóvan, who carries a secret burden that")
        slow_print("turns everything bittersweet. She may be the key to salvation...")

        slow_print("\nListen to the audiobook and audio SoundFX experience here on YouTube:")
        slow_print("https://youtube.com/playlist?list=PLHtltYqogOVJbPw5qm3QsESpLF4xWYYR4")

        slow_print("\nA Cosmic Hunger By: Mike Kowalewski.")
        slow_print("\n[WORK IN PROGRESS - More game content coming soon.]")
        slow_print("A PYTHON TEXT BASED GAME")
        slow_print("RPG By Mike Kowalewski & Grok Build as Coding Assistant and Teacher. LORE IS PROTECTED IP")

        slow_print("Yeah I know the code is super noob vibe coded, I am learning haha")


    else:
        slow_print("\nThe horde crashes into you, instantly killing you before you can finish entering the code.")
        slow_print("Everything goes dark...")
        print("\nYou have been overwhelmed... you failed humanity...")
        restart = input("Type 'restart' to try again: ").lower()
        if restart == "restart":
            main()
        return

    # Final restart option even after winning
    restart = input("\nType 'restart' to play again: ").lower()
    if restart == "restart":
        main()


main()

# RPG By Mike Kowalewski & Grok Build as Coding Assistant and Teacher. LORE IS PROTECTED IP
