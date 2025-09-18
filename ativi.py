import requests

print('Aqui estão os pratos e bebidas disponíveis no nosso cardápio!: frango,pizza, atum vencido' )

   
prato=input('digite seu prato')
bebida=input('diigte sua bebida')
mesa=input('digite a mesa')

pedido={
    'Prato':prato,
    'Bebida':bebida,
    'Mesa':mesa
}
requests.post('https://68c96307ceef5a150f64a2bc.mockapi.io/API/Restaurante',pedido)

pedido=requests.get('https://68c96307ceef5a150f64a2bc.mockapi.io/API/Restaurante')
print(pedido.json())

excluir= input('escolha oque voce quer excluir:')
requests.delete(f'https://68c96307ceef5a150f64a2bc.mockapi.io/API/Restaurante/{excluir}')

novo_pedido= input('digite o id que vai ser alterado ')

prato=input('digite seu prato')
bebida=input('diigte sua bebida')
mesa=input('digite a mesa')

pedido={
    'Prato':prato,
    'Bebida':bebida,
    'Mesa':mesa
}

requests.put(f'https://68c96307ceef5a150f64a2bc.mockapi.io/API/Restaurante/{novo_pedido}',pedido)