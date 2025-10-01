# main.py
from category import Category
from pprint import pprint 
import json
print("--- 1. Criação e Evento Inicial ---")
try:
    # 1. Cria uma Categoria nova
    category = Category(name="Música", description="Tudo sobre arte sonora", is_active=True)
    print(f"Categoria Criada (ID: {category.id[:8]}...)")
    print(f"Eventos após criação: {[e.__class__.__name__ for e in category.events]}")
except ValueError as e:
    print(f"Erro ao criar categoria: {e}")

print("\n--- 2. Serialização e Reconstrução ---")
category_dict = category.to_dict()
print("-> Serializado (to_dict):")
pprint(category_dict)

reconstructed_category = Category.from_dict(category_dict)
print("\n-> Verificação:")
print(f"Objetos são equivalentes? {category.to_dict() == reconstructed_category.to_dict()}")
# Teste de Eventos: O objeto reconstruído NÃO deve ter eventos iniciais
print(f"Eventos no objeto reconstruído: {[e.__class__.__name__ for e in reconstructed_category.events]}")

print("\n--- 3. Comportamento e Eventos ---")

category.update(name="Música Clássica", description="Gêneros do período barroco ao moderno")
print(f"Atualizado para: {category.name}")


category.deactivate()


category.activate()

print("\n--- 4. Lista Final de Eventos Disparados ---")

for i, event in enumerate(category.events):
    
    details = f"(Mudanças: {event.changes})" if event.__class__.__name__ == 'CategoryUpdated' else ""
    print(f"  {i+1}. {event.__class__.__name__} {details}")