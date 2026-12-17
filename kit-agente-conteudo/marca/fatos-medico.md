# MediCo: fatos do produto (fonte: PDF do site enviado em 10/10/2026, referencias/site-medico.pdf)

Usar só estes fatos nos posts. Não inventar números, prazos ou recursos.

## Para pacientes
- Slogan do site: "Marque sua consulta sem telefonar." / "Da busca ao atendimento, sem ligação e sem fila."
- **R$ 0 de taxa** para o paciente: paga só o valor da consulta.
- **82 especialidades em 11 áreas:** Medicina (26), Odontologia (9), Psicologia (7), Educação Física (6), Fisioterapia (6), Nutrição (6), Enfermagem (5), Fonoaudiologia (5), Biomedicina (4), Farmácia (4), Terapia Ocupacional (4).
- Atendimento presencial; triagem indica por onde começar. **NÃO citar teleconsulta / atendimento por vídeo: ainda não existe (usuário, 22/10/2026).**
- **Localização:** ao ligar a localização, a MediCo lista clínicas e especialidades perto da pessoa (é lista, não mapa com pinos) (usuário, 24/10/2026).
- Mostra **só horários realmente livres** na agenda de cada profissional.
- Pagamento online: **Pix, boleto, cartão (com parcelamento quando o cartão permite) e carteiras digitais (Apple Pay, Google Pay etc.)** (usuário, 02/11/2026; antes não citávamos Pix). Consulta confirmada quando o pagamento é aprovado.
- **3 lembretes por e-mail:** 48 h, 24 h e 2 h antes.
- **Cancelou com mais de 24 h:** reembolso integral e automático.
- **Código de 6 dígitos** informado ao profissional para concluir o atendimento.
- Protocolo, pagamentos e histórico ficam na conta. Criar conta é grátis.
- Fluxo em 5 passos: Encontre → Escolha o horário → Pague online → Receba lembretes → Confirme com o código.

## Para clínicas
- **Sem mensalidade, adesão ou valor fixo.** Comissão de **18% só sobre consulta paga**; tarifas da Stripe por conta da MediCo.
- Exemplo: consulta de R$ 200 → repasse de R$ 164 à clínica, separado automaticamente (Stripe Connect).
- Consulta é paga antes do atendimento. Cancelada ou não paga não gera cobrança.
- Recursos: agenda por profissional, repasse automático, painel da clínica (ocupação, ticket médio, cancelamentos, projeção), portal do profissional com prontuário, ações em lote, conclusão por código ("sem consulta fantasma").
- Toda clínica passa por análise da equipe MediCo.

## Segurança
- Cartão digitado em campo seguro da Stripe; a MediCo nunca recebe o número.
- LGPD: aceite explícito dos termos, com registro da versão.
- Senhas guardadas de forma irreversível, limite de tentativas, bloqueio de acessos suspeitos.

## Observação
- No PDF o site aparece em medi-co-web-brasil.vercel.app; o link oficial informado é https://medicoficial.com.br/ (fora do ar em 10/10/2026).
- É um site (web), não um app de loja: evitar "baixe o app".
