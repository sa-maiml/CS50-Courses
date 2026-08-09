import pandas as pd

data = {"Name": ["Mai Sakurajima", "Kiyotaka Ayanokouji", "Jinwoo Sung"],
        "Birthday": ["02.12.", "20.10.", "08.03."],
        "Anime Origin": ["Bunny Girl Senpai", "CotE", "Solo Leveling"]}

df = pd.DataFrame(data, index=("Character 1", "Character 2", "Character 3"))

new_row = pd.DataFrame(
    [{"Name": "Mahiru Shiina", "Birthday": "06.12.", "Anime Origin": "Angel Next Door"}], index=["Character 4"])

df = pd.concat([df, new_row])

print(df)
