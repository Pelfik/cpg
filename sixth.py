import sys
import requests

def download_url_and_get_all_hrefs(url):
    """
    Funkce stahne url predanou v parametru url pomoci volani response = requests.get(),
    zkontroluje navratovy kod response.status_code, ktery musi byt 200,
    pokud ano, najdete ve stazenem obsahu stranky response.content vsechny vyskyty
    <a href="url">odkaz</a> a z nich nactete url, ktere vratite jako seznam pomoci return
    """
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"Chyba: {response.status_code}")

    hrefs = []

    content = response.content.decode("utf-8")

    position = 0

    search_pattern = '<a href="'

    while True:
        start_pos = content.find(search_pattern, position)

        if start_pos == -1:
            break

        start_pos += len(search_pattern)
        end_pos = content.find('"', start_pos)

        if end_pos == -1:
            break

        href = content[start_pos:end_pos]
        hrefs.append(href)

        position = end_pos + 1

    # Máme vsechny hrefs i kdyz nejsou http/https
    return hrefs

if __name__ == "__main__":
    try:
        if len(sys.argv) < 2:
            print("Chyba: Nebyl zadán url.")
            sys.exit(1)
        url = sys.argv[1]
        hrefs = download_url_and_get_all_hrefs(url)
        for href in hrefs:
            print(href)
    # osetrete potencialni chyby pomoci vetve except
    except Exception as e:
        print(f"Program skoncil chybou: {e}")
