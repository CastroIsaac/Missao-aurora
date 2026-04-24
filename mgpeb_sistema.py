import math

# --- 1. MODELAGEM E ESTRUTURAS LINEARES ---
# Fila (Queue) principal de módulos aguardando autorização (FIFO)
fila_pouso = [
    {"id": "MED-01", "tipo": "Suporte Médico", "prioridade": 5, "combustivel": 15, "massa": 12},
    {"id": "ENG-02", "tipo": "Energia Solar", "prioridade": 4, "combustivel": 40, "massa": 25},
    {"id": "HAB-03", "tipo": "Habitação", "prioridade": 3, "combustivel": 30, "massa": 30},
    {"id": "LOG-04", "tipo": "Logística", "prioridade": 1, "combustivel": 50, "massa": 22},
    {"id": "LAB-05", "tipo": "Laboratório", "prioridade": 2, "combustivel": 18, "massa": 18},
]

# Lista auxiliar para módulos que completaram a operação
lista_pousados = []  

# Pilha (Stack) para módulos em situação de alerta (LIFO)
alerta_critico = []  

# --- 2. ALGORITMOS DE ORDENAÇÃO E BUSCA ---

def ordenar_fila_prioridade(fila):
    """
    Algoritmo Clássico: Bubble Sort.
    Ordena a fila com base na prioridade (Decrescente: 5 para 1).
    """
    n = len(fila)
    for i in range(n):
        for j in range(0, n - i - 1):
            if fila[j]['prioridade'] < fila[j+1]['prioridade']:
                # Troca de posição (Swap)
                fila[j], fila[j+1] = fila[j+1], fila[j]

def buscar_modulo_por_id(fila, id_procurado):
    """
    Algoritmo Clássico: Busca Linear.
    Localiza um módulo específico na fila.
    """
    for modulo in fila:
        if modulo['id'] == id_procurado:
            return modulo
    return None

# --- 3. REGRAS DE DECISÃO (LÓGICA BOOLEANA) ---

def autorizar_pouso(modulo, clima_ok, sensores_ok):
    """
    Implementação da Função Booleana: P = (A or B) and C
    A: Combustível Crítico (< 20%)
    B: Clima Estável (clima_ok)
    C: Sensores Funcionais (sensores_ok)
    """
    combustivel_critico = modulo['combustivel'] < 20
    
    # Simulação da expressão booleana modelada no relatório
    pouso_autorizado = (combustivel_critico or clima_ok) and sensores_ok
    return pouso_autorizado

# --- 4. EXECUÇÃO DO SISTEMA (PROTÓTIPO MGPEB) ---

print("--- MGPEB - INICIANDO SISTEMA DE GERENCIAMENTO DE POUSO ---")

# Passo 1: Organizar a fila por prioridade antes de iniciar os pousos
ordenar_fila_prioridade(fila_pouso)

# Passo 2: Processar a fila (Estrutura de Repetição)
while fila_pouso:
    # Remove o primeiro da fila (Conceito de Queue)
    modulo_atual = fila_pouso.pop(0)
    print(f"\n[SISTEMA] Analisando {modulo_atual['id']} - Tipo: {modulo_atual['tipo']}")
    
    # Condições simuladas (Em um sistema real, viriam de sensores externos)
    estabilidade_clima = True
    integridade_sensores = True
    
    # Validação via lógica booleana
    if autorizar_pouso(modulo_atual, estabilidade_clima, integridade_sensores):
        print(f"   >>> SUCESSO: {modulo_atual['id']} autorizado. Iniciando pouso...")
        lista_pousados.append(modulo_atual)
    else:
        print(f"   >>> ALERTA: {modulo_atual['id']} negado. Movendo para Pilha de Alerta.")
        alerta_critico.append(modulo_atual)

# --- 5. RESULTADOS FINAIS ---
print("\n" + "="*40)
print("RELATÓRIO DE FINALIZAÇÃO - BASE AURORA")
print(f"Módulos em Solo: {len(lista_pousados)}")
print(f"Módulos em Alerta Orbital: {len(alerta_critico)}")
print("="*40)