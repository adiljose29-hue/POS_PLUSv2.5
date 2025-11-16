def aplicar_correcoes_emergencia():
    """Aplica correções emergenciais para métodos faltantes"""
    
    # Adiciona métodos faltantes ao LoggerPerformance se necessário
    import types
    
    def log_tecla_processada(self, tecla: str, valida: bool = True):
        """Método de compatibilidade para teclas processadas"""
        self.log_tecla(tecla, "processada")
    
    def mostrar_relatorio_performance(self):
        """Método de compatibilidade para mostrar relatório"""
        self.mostrar_relatorio_performance()
    
    # Aplica os métodos se não existirem
    try:
        from main1 import LoggerPerformance
        
        if not hasattr(LoggerPerformance, 'log_tecla_processada'):
            LoggerPerformance.log_tecla_processada = log_tecla_processada
            print("✅ log_tecla_processada adicionado")
        
        if not hasattr(LoggerPerformance, 'mostrar_relatorio_performance'):
            LoggerPerformance.mostrar_relatorio_performance = mostrar_relatorio_performance
            print("✅ mostrar_relatorio_performance adicionado")
            
    except Exception as e:
        print(f"⚠️ Não foi possível aplicar correções: {e}")

# Executa as correções
aplicar_correcoes_emergencia()