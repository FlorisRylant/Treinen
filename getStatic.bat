curl -L "https://api-management-opendata-production.azure-api.net/api/gtfs/feed/nmbssncb/static/" --output "DataNew.zip" -H "bmc-partner-key: 4cde89c2c4d548ecb20f5569ba64fe51"
mkdir "C:\Users\flori\Desktop\Programmeren\NMBS\treinData\Treinen\Data"
tar -xf "DataNew.zip" -C "C:\Users\flori\Desktop\Programmeren\NMBS\treinData\Treinen\Data"