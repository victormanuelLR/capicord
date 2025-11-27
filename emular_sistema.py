from User import User
from Profile import Profile
from Server import Server
from ServerMember import ServerMember
from Channels import *


# ==== CRIA USUÁRIOS ====
usr1 = User(1, "victor", 12345, "victor@gmail.com", "(89)98150-4990")
usr2 = User(2, "ana", 54321, "ana@gmail.com", "(11)90000-0000")
usr3 = User(3, "teste", 99999, "t@gmail.com", "(21)98888-7777")

# ==== CRIA PERFIS ====
prf1 = Profile(1, usr1, {}, "Victorzin")
prf2 = Profile(2, usr2, {})
prf3 = Profile(3, usr3, {}, "Testando")

# ==== CRIA SERVIDOR ====
serv = Server(10, "Servidor Legal")

# ==== CRIA MEMBROS DO SERVIDOR ====
m1 = ServerMember(prf1, serv)
m2 = m1.add_new_member(prf2)
m3 = m1.add_new_member(prf3)

# ==== CRIA CANAL DE TEXTO ====
c_txt = Channel_Text(100, "geral")

# ==== CRIA MENSAGENS ====
msg1 = Message(prf1, "Olá pessoal!")
msg2 = Message(prf2, "Boa tarde!")
msg3 = Message(prf3, "Testando mensagem")

# ==== ADICIONA MENSAGENS ====
c_txt.receive_information(msg1)
c_txt.receive_information(msg2)
c_txt.receive_information(msg3)

# ==== MOSTRAR MENSAGENS ====
print("ANTES DA REMOÇÃO:")
print(c_txt.display_information())

# ==== REMOVER UMA MENSAGEM ====
c_txt.remove_information(msg2.id)

print("\nDEPOIS DA REMOÇÃO:")
print(c_txt.display_information())

# ==== PROMOVER E REBAIXAR OPERADORES ====
print("\nOPERADORES ATUAIS:")
print(serv.operators)

m1.promote_to_operator(m3.id)
print("\nApós promover m3:")
print(serv.operators)

m1.demote_to_member(m3.id)
print("\nApós rebaixar m3:")
print(serv.operators)


print("\n=== Criando novos usuários para testes ===\n")

# Usuários adicionais
usr4 = User(4, "carlos", 67890, "carlos@gmail.com", "(31)99988-7777")
usr5 = User(5, "fernanda", 11223, "fernanda@gmail.com", "(41)98877-6655")

# Testando atualizações em usr1
print("Atualizando informações de usr1...")

usr1.update_email("victor_new@gmail.com", 12345)
print(f"- Email atualizado: {usr1.email}")

usr1.update_phone_number("(89)98150-1111", 12345)
print(f"- Telefone atualizado: {usr1.phone_number}")

usr1.update_password(54321, 12345)
print("- Senha atualizada com sucesso.")

# Perfis adicionais
print("\n=== Criando novos perfis ===\n")

prf4 = Profile(4, usr4, {}, "Carlinhos")
prf5 = Profile(5, usr5, {})

# Alterações em perfis já existentes
print("Alterando exibição do perfil prf2...")
prf2.display_name = "Aninha"
print(f"- Novo display name: {prf2.display_name}")

print("Atualizando bio do prf1...")
prf1.bio = "Entusiasta de tecnologia e games."
print(f"- Nova bio: {prf1.bio}")

# Servidores adicionais
print("\n=== Criando novo servidor ===\n")

serv2 = Server(20, "Servidor Amigos")

# Membros de servidor
print("Adicionando membros aos servidores...\n")

m4 = ServerMember(prf4, serv)
m5 = ServerMember(prf5, serv2)
m6 = m5.add_new_member(prf1)  # adiciona prf1 ao serv2 também

print("Membros no servidor principal:")
for mid, member in serv.members.items():
    print(f"- {member.user_profile.display_name} (ID: {mid})")

print("\nMembros no Servidor Amigos:")
for mid, member in serv2.members.items():
    print(f"- {member.user_profile.display_name} (ID: {mid})")

# Testes de operador
print("\n=== Testando promoções no Servidor Amigos ===\n")

print("Operadores antes da promoção:")
print(serv2.operators)

m5.promote_to_operator(m6.id)
print("\nDepois da promoção de m6:")
print(serv2.operators)

m5.demote_to_member(m6.id)
print("\nDepois da reversão da promoção:")
print(serv2.operators)

# Canais adicionais
print("\n=== Criando e adicionando canais ===\n")

c_txt2 = Channel_Text(101, "avisos")
c_voice = Channel_Voice(200, "Sala de Voz 1")

serv.add_text_channel(c_txt2)
serv.add_voice_channel(c_voice)

print("Canais do servidor principal:")
print(f"- Texto: {[c.name for c in serv.channel_text_list]}")
print(f"- Voz: {[c.name for c in serv.channel_voice_list]}")

# Mensagens
print("\n=== Enviando mensagens ===\n")

msg4 = Message(prf4, "Bem-vindos ao servidor!")
msg5 = Message(prf5, "Olá a todos!")

c_txt2.receive_information(msg4)
c_txt2.receive_information(msg5)

print("Mensagens em #avisos:")
print(c_txt2.display_information())

# Remoção de mensagem
print("\nRemovendo mensagem de Fernanda...\n")
c_txt2.remove_information(msg5.id)

print("Mensagens restantes em #avisos:")
print(c_txt2.display_information())

# Eventos de canal de voz (conceitual)
print("\n=== Teste de eventos no canal de voz ===\n")
c_voice.receive_information("join_call", prf1)
print(f"{prf1.display_name} entrou (conceitualmente) na sala '{c_voice.name}'.")
