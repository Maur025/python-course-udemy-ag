name = 'Mauro Moya'
course = 'Curso de Python'
name_upper = name.upper()

print(name == name_upper)
print(name_upper)
print(name)
print(course.lower())

words = 'curso de python'
print(words.capitalize())
print(words.title())

words = '    hola Mauro  '
print(words.strip())
print(words.lstrip())
print(words.rstrip())

text = 'hola Java'
new_text = text.replace('Java', 'Python')
print(text)
print(new_text)

text = 'Mauro,Moya,Python,Java,Angular'
data_list = text.split(',')
print(data_list[2])
print(data_list[4])
print(data_list)

data = ['Mauro2', 'Moya2', 'Python2', 'Java2', 'Angular2']
text = '/'.join(data)
print(text)

text = 'hola, Mauro que tal como estas!'
print(text.find('tal'))
print(text.index('como'))

print(text.startswith('Mauro'))
print(text.endswith('estas!'))

number = '1234'
decimal = '1234.45'
text = 'Python'
mix = 'Python3'

print(number.isnumeric())
print(number.isdigit())
print(decimal.isdecimal())
print(mix.isalnum())
print(mix.isalpha())
print(text.isalpha())

# Cuándo usar cada uno
# • isdecimal() → Útil cuando solo quieres números enteros puros (0-9), sin signos ni formatos extraños.
# • isdigit() → Más flexible, permite números con superíndices y subíndices.
# • isnumeric() → El más amplio, reconoce fracciones y otros caracteres numéricos Unicode.

text = '    hola Mauro como estas, bienvenido al curso de Python!      '
text_clean = text.strip().capitalize().title()
print(text_clean)

new_text = text_clean.replace('Curso De Python', 'Curso de Python 3')
print(new_text)

words = new_text.split()
print(words)
