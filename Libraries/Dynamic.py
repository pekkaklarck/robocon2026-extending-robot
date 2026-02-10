class Dynamic:

    def get_keyword_names(self):
        return ["Keyword", "Keyword with arguments"]

    def run_keyword(self, name, args, named_args):
        print(f"Running keyword '{name}' with {args} and {named_args}.")

    def get_keyword_arguments(self, name):
        if name == "Keyword with arguments":
            return ["first", "second=default"]
        return []
