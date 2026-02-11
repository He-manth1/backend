# Add Azure SQL Firewall Rule

## Using Azure CLI

Run this command to add your IP address to the Azure SQL firewall:

```bash
az sql server firewall-rule create \
  --resource-group <your-resource-group-name> \
  --server infi-dev \
  --name AllowMyIP \
  --start-ip-address 49.206.134.143 \
  --end-ip-address 49.206.134.143
```

Replace `<your-resource-group-name>` with your actual resource group name.

## Using Azure Portal

1. Navigate to [Azure Portal](https://portal.azure.com)
2. Search for "SQL servers" and select your server `infi-dev`
3. Go to **Security** → **Networking** (or **Firewalls and virtual networks**)
4. Click **Add client IP** or manually add:
   - **Rule name**: `MyDevelopmentIP`
   - **Start IP address**: `49.206.134.143`
   - **End IP address**: `49.206.134.143`
5. Click **Save**
6. Wait 2-5 minutes for the change to propagate

## Alternative: Allow All Azure Services

If you want to allow all Azure services (less secure but easier for development):

1. In the same Firewall settings page
2. Enable **Allow Azure services and resources to access this server**
3. Click **Save**

## Verify Your Current IP

If your IP changes, you can check your current IP by visiting:
- https://whatismyipaddress.com/
- Or run: `curl ifconfig.me` (Linux/Mac) or check in PowerShell

## After Adding the Rule

1. Wait 2-5 minutes for the firewall rule to take effect
2. Try your application again
3. The connection should now work


