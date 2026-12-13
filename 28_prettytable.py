from prettytable import PrettyTable

table = PrettyTable()
table.field_names = ["Wave Name", "Country", "Left/Right", "Level", "Water"]
table.add_row(["The Peak", "Indonesia", "Right", "Medium", "Hot" ])
table.add_row(["Crazy Left", "Portugal", "Left", "Hard", "Cold" ])
table.add_row(["Perfect Left", "Indonesia", "Left", "Hard", "Cold" ])
table.add_row(["Andrin", "Espanha", "Both", "Medium", "Cold" ])
table.add_column("Test", ["TESTE", "TESTE", "TEXT", "TESTE"])

print(table.align)
table.align["Wave Name"] = "l"
table.align["Country"] = "l"
table.align["Left/Right"] = "c"
table.align["Level"] = "c"
table.align["Water"] = "l"
print(table)
