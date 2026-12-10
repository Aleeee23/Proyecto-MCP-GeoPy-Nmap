from fastmcp import FastMCP
import nmap

mcp = FastMCP("Servidor Nmap")


@mcp.tool()
def escanear_puertos(host: str = "127.0.0.1") -> dict:
    """Escanea puertos comunes del equipo local."""

    if host not in ("127.0.0.1", "localhost"):
        return {"error": "Solo se permite el equipo local"}

    try:
        scanner = nmap.PortScanner()

        scanner.scan(
            hosts="127.0.0.1",
            ports="22,80,443",
            arguments="-sT"
        )

        resultados = []

        for ip in scanner.all_hosts():
            for protocolo in scanner[ip].all_protocols():
                for puerto, datos in scanner[ip][protocolo].items():
                    resultados.append({
                        "ip": ip,
                        "puerto": puerto,
                        "estado": datos["state"],
                        "servicio": datos["name"]
                    })

        return {"resultados": resultados}

    except Exception as error:
        return {"error": str(error)}


if __name__ == "__main__":
    mcp.run(transport="stdio")
