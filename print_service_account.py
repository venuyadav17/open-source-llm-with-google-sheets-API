from oauth2client.service_account import ServiceAccountCredentials

creds = ServiceAccountCredentials.from_json_keyfile_name(
    "service_account.json", []
)

print("SERVICE ACCOUNT USED BY CODE:")
print(creds.service_account_email)
