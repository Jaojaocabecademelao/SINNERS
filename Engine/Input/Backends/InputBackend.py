"Código de Backend para Input em python, utiliza ABC (Abstract Base Classes) e métodos abstratos"

import abc

class InputBackend(abc.ABC):

    @abc.abstractmethod
    def inicializar(self) -> bool:
        """
           Método de inicialização do InputBackend.py.
           
           Uma inicialização (retorno: booleano True) bem-sucedida significa que o método inicializar() não encontrou 
           nenhum erro relacionado à sua execução dentro do próprio runtime, presentes em Raises.
           
           Raises:
           Em caso de erros, o método pode lançar Exceptions, como:
           1. Condição - blablablabla; [placeholder]Exception

           2. Condição - blablablabla; [placeholder]Exception

           3. Condição - blablablabla; [placeholder]Exception

        """

        ...

    @abc.abstractmethod
    def ler_eventos(self) -> tuple:
        """
           Método de leitura de eventos do InputBackend.py.
           
           Uma leitura correta (retorno: Tupla) bem-sucedida significa que o método ler_eventos() não encontrou 
           nenhum erro relacionado à sua execução dentro do próprio runtime, presentes em Raises.
           
           Raises:
           Em caso de erros, o método pode lançar Exceptions, como:
           1. Condição - blablablabla; [placeholder]Exception
           2. Condição - blablablabla; [placeholder]Exception

           3. Condição - blablablabla; [placeholder]Exception
        """
        
        # tupla_eventos = tuple() - É esperado que a tupla seja criada e preenchida no fim da execução do método
        # return tupla_eventos
        
        ...