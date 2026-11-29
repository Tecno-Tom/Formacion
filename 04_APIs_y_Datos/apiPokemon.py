from urllib.error import HTTPError, URLError


from datos_pokemon import obtener_datos_pokemon


identificador = input("Escribe el nombre o numero de Pokedex del Pokemon: ").strip()
if not identificador:
   print("Debes escribir un nombre o numero de Pokedex.")
   raise SystemExit(1)


try:
   datos_pokemon = obtener_datos_pokemon(identificador)
except HTTPError as error:
   if error.code == 404:
       print(f"No se encontro un Pokemon con el identificador '{identificador}'.")
   else:
       print(f"PokéAPI respondio con un error HTTP: {error.code}.")
   raise SystemExit(1) from error
except URLError as error:
   print(f"No se pudo conectar con PokéAPI: {error.reason}.")
   raise SystemExit(1) from error
print(f"\n--- Datos del Pokémon '{identificador}' ---\n")
print(datos_pokemon)
print (" @@@@@ @@@@ @@@  @@@  @@@  @@@  @@@@@  @@@@@  @@@  @@@  @@@  @@@  @@@  @@@  @@@")
# 1. Acceso a datos directos
print(f"Pokémon: {datos_pokemon['name'].capitalize()}")
print(f"ID Pokedex: #{datos_pokemon['id']}")
print(f"Peso: {datos_pokemon['weight']}")


# 2. Recorrido de tipos
mis_tipos = []
for elemento in datos_pokemon["types"]:
   nombre_tipo = elemento["type"]["name"]
   mis_tipos.append(nombre_tipo)


print(f"\nTipos del Pokémon: {mis_tipos}")
