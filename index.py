import ssl
import httpx2
from config import config
import base64
import truststore


async def create_index(collection_id: int, collection_name: str, encryption_key: bytes, jwt_token: str, path: str):
    encryption_key_str = base64.urlsafe_b64encode(encryption_key).decode()
    try:
        async with httpx2.AsyncClient(verify=False if config.debug_mode else truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)) as client:
            await client.post(
                f'{config.index_api_url}/indexing_collection',
                json={'collection_id': collection_id, 'collection_name': collection_name,
                      'encryption_key': encryption_key_str, 'jwt_token': jwt_token, 'path': path},
            )
    except httpx2.TimeoutException as e:
        pass


async def indexing_files(collection_id: int, collection_name: str, encryption_key: bytes, jwt_token: str, files: list[str], is_force: bool = False):
    encryption_key_str = base64.urlsafe_b64encode(encryption_key).decode()
    try:
        async with httpx2.AsyncClient(verify=False if config.debug_mode else truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)) as client:
            await client.post(
                f'{config.index_api_url}/indexing_files',
                json={'collection_id': collection_id, 'collection_name': collection_name,
                      'encryption_key': encryption_key_str, 'jwt_token': jwt_token, 'files': files, 'is_force': is_force},
            )
    except httpx2.TimeoutException as e:
        pass


async def indexing_collection(collection_id: int, collection_name: str, encryption_key: bytes, jwt_token: str, path: str, is_force: bool = False):
    encryption_key_str = base64.urlsafe_b64encode(encryption_key).decode()
    try:
        async with httpx2.AsyncClient(verify=False if config.debug_mode else truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)) as client:
            await client.post(
                f'{config.index_api_url}/indexing_collection',
                json={'collection_id': collection_id, 'collection_name': collection_name,
                      'encryption_key': encryption_key_str, 'jwt_token': jwt_token, 'path': path, 'is_force': is_force},
            )
    except httpx2.TimeoutException as e:
        pass


async def delete_index(collection_id: int, collection_name: str, files: list[str]):
    try:
        async with httpx2.AsyncClient(verify=False if config.debug_mode else truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)) as client:
            await client.post(
                f'{config.index_api_url}/delete_files',
                json={'collection_id': collection_id,
                      'collection_name': collection_name, 'files': files},
            )
    except httpx2.TimeoutException as e:
        pass


async def get_status() -> dict[str, str | int]:
    status = {'name': 'index-api', 'host': config.index_api_url.replace('http://', '').replace(
        'https://', '').split(':')[0], 'type': 'api', 'port': int(config.index_api_url.split(':')[-1])}
    try:
        async with httpx2.AsyncClient(verify=False if config.debug_mode else truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)) as client:
            response = await client.get(
                f'{config.index_api_url}/status',
            )
        if response.status_code == 200:
            return status | response.json()
        else:
            return status | {'status': 'failed'}
    except httpx2.TimeoutException as error:
        return status | {'status': 'inactive', 'detail': f'Failed to get status: {error}'}
