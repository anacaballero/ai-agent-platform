# Chuleta · Landing zone (árbol de management groups) en Azure CLI

Cuenta "rachel", creada el 20 dic 2026. Coste 0. Se hace UNA vez: los management groups viven en el tenant
y se quedan hasta que alguien los borre (no hay que recrearlos en cada sesión).

## 1. Qué es estándar de Microsoft y qué es nuestro
- Estándar (Learn, Cloud Adoption Framework > Management groups): raíz intermedia > Platform (Management,
  Connectivity, Identity, Security) · Landing zones (Corp, Online, Local) · Sandboxes · Decommissioned.
- Nuestro: los IDs en minúscula (alz, platform…), no crear "Local" (no verificado), y poner security bajo platform
  (confianza MODERADA). En empresa esto lo crea el ALZ accelerator (Bicep/Terraform), no a mano.

## 2. Crear el árbol (pegar en Cloud Shell, Bash)
```bash
az account management-group create --name alz --display-name "ALZ (organization root)"

for mg in platform landingzones sandbox decommissioned; do
  az account management-group create --name "$mg" --display-name "$mg" --parent alz
done

for mg in management connectivity identity security; do
  az account management-group create --name "$mg" --display-name "$mg" --parent platform
done

for mg in corp online; do
  az account management-group create --name "$mg" --display-name "$mg" --parent landingzones
done
```
- Sin `--parent` → cuelga del Tenant Root Group. `create` sobre un grupo que ya existe no borra nada.

## 3. Mover la subscription a sandbox
```bash
SUB_ID=$(az account show --query id -o tsv)
az account management-group subscription add --name sandbox --subscription "$SUB_ID"
```

## 4. Ver el árbol
- Portal: buscar "Management groups" y desplegar Tenant Root Group.
- JSON resumido:
```bash
az account management-group show --name alz --expand --recurse \
  --query "children[].{name:name, children:children[].name}" -o json
```
- Dibujado con ramas: el contenido de `show_tree.sh` (az + jq).
- Guardar el JSON en un fichero: `... -o json > arbol.json` y luego `cat arbol.json`.

## 5. Deshacer (solo si se quiere borrar todo; de abajo arriba)
```bash
az account management-group subscription remove --name sandbox --subscription "$SUB_ID"
for mg in corp online management connectivity identity security platform landingzones sandbox decommissioned alz; do
  az account management-group delete --name "$mg"
done
```
Un grupo con hijos o con subscriptions no se puede borrar: por eso va de abajo arriba.
