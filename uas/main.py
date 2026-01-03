import panda as pd

column_subset = [
    'nama',
    'umur',
    'gaji',
    'departemen'
]

df = pd.read_csv('data.csv', usecols=column_subset)

