# encurtador_de_link

Projeto de um encurtador de URLs desenvolvido do zero com foco exclusivo em **Programação Orientada a Objetos (POO)**, priorizando modelagem limpa, encapsulamento, responsabilidade única e código testável sem dependência de frameworks web.

## Objetivos arquiteturais
- Aplicar os quatro pilares da POO (Abstração, Encapsulamento, Herança e Polimorfismo)
- Isolar completamente as regras de negócio da interface de entrada/saída (CLI)
- Trabalhar com repositórios desacoplados (em memória ou persistência em arquivo/banco)
- Garantir validação de domínio dentro das próprias entidades

## Funcionalidades planejadas
- [ ] Validação e encapsulamento de URLs originais
- [ ] Geração de códigos curtos únicos (ex.: Base62 ou hash curto)
- [ ] Resolução de código curto para a URL original com contabilização de acessos
- [ ] Histórico e listagem de links cadastrados
- [ ] Tratamento de exceções de domínio (URL inválida, código inexistente, colisão)