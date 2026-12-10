from cli import menu


def main():
    print("=" * 50)
    print("Akıllı Geri Dönüşüm ve Atık Yönetimi Sistemi")
    print("Sistem başlatılıyor...")
    print("=" * 50)

    try:
        menu()

    except KeyboardInterrupt:
        print("\nProgram kullanıcı tarafından kapatıldı.")


if __name__ == "__main__":
    main()
