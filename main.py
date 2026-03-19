from monitor import get_network_stats, active_connections
from sniffer import start_sniffing
from ui import show_menu

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        get_network_stats()
    elif choice == "2":
        active_connections()
    elif choice == "3":
        start_sniffing()
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice")