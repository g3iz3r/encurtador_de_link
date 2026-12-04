class Link:
    def __init__(self, url_original: str, codigo: str):
        self.__url_original = url_original
        self.__codigo = codigo

    @property  # Getter
    def url_original(self):
        return self._url_original

    @property  # Getter
    def codigo(self):
        return self.__codigo

    @property  # Getter
    def url_encurtada(self):
        return f"minilink/{self.__codigo}"
