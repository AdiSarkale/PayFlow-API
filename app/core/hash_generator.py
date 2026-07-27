import hashlib


class HashGenerator:

    @staticmethod
    async def generate(data: str, algorithm: str = 'sha256') -> str:


        byte_data = data.encode('utf-8')

        hash_object = hashlib.new(algorithm,byte_data)

        return hash_object.hexdigest()


