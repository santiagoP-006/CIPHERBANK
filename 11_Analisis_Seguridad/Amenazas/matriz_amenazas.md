# Matriz de amenazas

| ID | Amenaza | Impacto | Control |
|---|---|---|---|
| T01 | Modificación de órdenes | Crítico | Firma digital |
| T02 | Robo de información | Alto | AES-256-GCM |
| T03 | Reenvío de órdenes | Alto | Identificadores únicos |
| T04 | Robo de clave privada | Alto | Protección de claves |
| T05 | Suplantación de identidad | Alto | Verificación de claves públicas |
| T06 | Pérdida de claves | Alto | Copias de seguridad |
| T07 | Alteración de archivos cifrados | Medio | AES-GCM |
| T08 | Uso de clave AES incorrecta | Medio | Autenticación AES-GCM |

## Evaluación de riesgos

Se utiliza una escala de 1 a 3:

- Probabilidad: 1 baja, 2 media, 3 alta.
- Impacto: 1 bajo, 2 medio, 3 alto.

Riesgo = Probabilidad × Impacto.

| Amenaza | Probabilidad | Impacto | Riesgo |
|---|---:|---:|---:|
| T01 | 3 | 3 | 9 Alto |
| T02 | 2 | 3 | 6 Alto |
| T03 | 2 | 3 | 6 Alto |
| T04 | 2 | 3 | 6 Alto |
| T05 | 2 | 3 | 6 Alto |
| T06 | 2 | 3 | 6 Alto |
| T07 | 2 | 2 | 4 Medio |
| T08 | 2 | 2 | 4 Medio |