from src.metalstorm import MetalStormClient

def main() -> None:
    client = MetalStormClient()

    print("=== METALSTORM PLAYLIST CREATOR ===")
    style = input("Podaj styl (np. Deathcore, Folk) lub Enter: ").strip()
    time_val = input("Podaj rok (np. 2016) lub dekadę (np. 201) lub Enter: ").strip()

    print(f"\nSzukam: Styl={style or 'Wszystkie'}, Okres={time_val or 'Wszystkie'}")

    client.fetch_top_albums(
        album_style=style if style else None,
        time_val=time_val if time_val else None
    )

if __name__ == "__main__":
    main()
