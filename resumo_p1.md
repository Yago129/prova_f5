

## 1. Dataclasses
O `@dataclass` é um **decorador** do Python que simplifica a criação de classes cujo foco principal é o armazenamento de dados.

* **Funcionalidade:** Ele gera automaticamente métodos essenciais como o construtor (`__init__`), a representação para impressão (`__repr__`) e a comparação de igualdade (`__eq__`), eliminando a necessidade de escrever código repetitivo (boilerplate).

* **Importância no DDD:** É amplamente utilizado para definir **Entidades** (como a `Category`) e **Objetos de Valor** de maneira concisa e legível.

## 2. Decoradores (Decorators)
Decoradores são um padrão de design em Python (identificados pelo símbolo **`@`**) que permite **envolver** e **modificar** o comportamento de funções, métodos ou classes **sem alterar seu código-fonte**.

* **Funcionalidade:** Agem como "envolvedores" que injetam lógica adicional (como logging, validação ou, no caso do `@dataclass`, a geração de métodos) de forma limpa e modular.
* **Exemplos:** `@dataclass`, `@staticmethod`, `@classmethod`.

## 3. @staticmethod
É um **decorador** específico que define um método dentro de uma classe, mas que **não requer acesso** à instância da classe (`self`) nem à própria classe (`cls`).

* **Funcionalidade:** O método se comporta como uma função regular, agrupada dentro da classe por uma questão de organização ou escopo lógico. É útil para funções utilitárias que operam apenas em argumentos passados.

## 4. Eventos de Domínio (Domain Events)
São objetos que representam **algo significativo que aconteceu no domínio de negócio** e que interessa a outros componentes do sistema (ex: `CategoryUpdated`).

* **Funcionalidade:** Permitem o **desacoplamento** do sistema. O módulo que causa a mudança dispara o evento, e outros módulos (ouvintes) podem reagir sem depender diretamente do módulo original.
* **Importância:** Cruciais em arquiteturas orientadas a eventos e para gerenciar a comunicação entre diferentes **Agregados** no DDD de forma flexível.

## 5. DDD (Domain-Driven Design)
É uma abordagem de desenvolvimento de software focada em alinhar a implementação técnica do código com as **regras de negócio** e a **linguagem** utilizada pelos especialistas do domínio.

* **Objetivo:** Construir sistemas mais claros, fáceis de manter e que refletem com precisão a complexidade do negócio.
* **Conceitos Principais:**
    * **Linguagem Ubíqua:** Uso da mesma terminologia no código e nas conversas.
    * **Entidades:** Objetos que possuem identidade e ciclo de vida (ex: a `Category`).
    * **Agregados:** Agrupamentos de Entidades e Objetos de Valor que garantem a consistência dos dados.