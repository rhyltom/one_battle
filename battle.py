from character import Character

def start_battle():
    player = Character("Herói", 50, 10, 5)
    enemy = Character("Goblin", 30, 8, 3)

    print("⚔️ BATALHA COMEÇA!\n")

    while player.hp > 0 and enemy.hp > 0:

        print(f"\n{player.name}: {player.hp} HP")
        print(f"{enemy.name}: {enemy.hp} HP")

        print("\n1 - Atacar")
        print("2 - Defender")
        print("3 - Curar")

        choice = input("Escolhe ação: ")

        if choice == "1":
            damage = player.deal_damage()
            real_damage = enemy.take_damage(damage)
            print(f"\n🔥 Causaste {real_damage} de dano!")

        elif choice == "2":
            player.defend()
            print("\n🛡️ Estás a defender!")

        elif choice == "3":
            player.hp += 8
            print("\n✨ Recuperaste 8 HP!")

        else:
            print("Opção inválida!")
            continue

        if enemy.hp > 0:
            damage = enemy.deal_damage()
            real_damage = player.take_damage(damage)
            print(f"\n💀 O {enemy.name} causou {real_damage} de dano!")

    if player.hp > 0:
        print("\n🏆 Venceste a batalha!")
    else:
        print("\n☠️ Foste derrotado...")