from fastmcp import FastMCP
from geopy.distance import geodesic
from geopy.geocoders import Nominatim

mcp = FastMCP("Servidor GeoPy")

geolocalizador = Nominatim(
    user_agent="proyecto_geopy_cesun",
    timeout=10
)


def calcular_distancia(punto1, punto2, unidad):
    distancia = geodesic(punto1, punto2)

    unidades = {
        "km": distancia.kilometers,
        "m": distancia.meters,
        "mi": distancia.miles
    }

    if unidad not in unidades:
        raise ValueError("Utiliza km, m o mi")

    return round(unidades[unidad], 2)


@mcp.tool()
def distancia_entre_coordenadas(
    lat1: float,
    lon1: float,
    lat2: float,
    lon2: float,
    unidad: str = "km"
) -> dict:
    """Calcula la distancia entre dos coordenadas."""

    try:
        if not (-90 <= lat1 <= 90 and -90 <= lat2 <= 90):
            raise ValueError("Latitud inválida")

        if not (-180 <= lon1 <= 180 and -180 <= lon2 <= 180):
            raise ValueError("Longitud inválida")

        resultado = calcular_distancia(
            (lat1, lon1),
            (lat2, lon2),
            unidad
        )

        return {
            "distancia": resultado,
            "unidad": unidad
        }

    except Exception as error:
        return {"error": str(error)}


@mcp.tool()
def distancia_entre_direcciones(
    direccion1: str,
    direccion2: str,
    unidad: str = "km"
) -> dict:
    """Calcula la distancia entre dos direcciones."""

    try:
        origen = geolocalizador.geocode(direccion1)
        destino = geolocalizador.geocode(direccion2)

        if origen is None or destino is None:
            return {"error": "No se encontró una dirección"}

        resultado = calcular_distancia(
            (origen.latitude, origen.longitude),
            (destino.latitude, destino.longitude),
            unidad
        )

        return {
            "origen": origen.address,
            "destino": destino.address,
            "distancia": resultado,
            "unidad": unidad
        }

    except Exception as error:
        return {"error": str(error)}


if __name__ == "__main__":
    mcp.run(transport="stdio")
