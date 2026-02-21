lista=[]
lista_b=[]
lista_c=[]
lista_legajos=[]
respuesta=True
while respuesta:
    desicion=input("desea agregar un paciente? si/no")
    if desicion == "si":
      legajo=int(input("ingrese legajo del paciente"))
      nombre=input("ingrese nombredel paciente")
      tipo=input("ingrese tipo de paciente")
      if legajo not in lista_legajos:p
            lista.append(nombre)
            lista.append(legajo)
            lista_legajos.append(legajo)
            lista.append(tipo)pp
            id_tipo=tipo[:2]
            id_lejago=str(legajo)[-4:]
            id_nombre=nombre[:1]
            id=f"{id_tipo}{id_lejago}{id_nombre}"
            lista_b.append(nombre)
            lista_b.append(legajo)
            lista_b.append(id.lower())
    else:
            print("el legajo ya existe, ingrese nuevamente")
            respuesta=False
c_internados=lista.count("internado")
c_ambulatorios=lista.count("ambulatorio")
c_terapia=lista.count("terapia")
lista_c.append("internados")p
lista_c.append(c_internados)
lista_c.append("ambulatorios")
lista_c.append(c_ambulatorios)
lista_c.append("terapia")
lista_c.append(c_terapia)
print("lista de pacientes")
print(lista)      
print("lista con id de pacientes")
print(lista_b)