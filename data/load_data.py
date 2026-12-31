import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from ucimlrepo import fetch_ucirepo

load_dotenv(override=True)

admin = create_engine(os.environ["DATABASE_URL_ADMIN"])

heart = fetch_ucirepo(id=45).data
df = pd.concat([heart.features, heart.targets], axis=1)
df["disease"] = (df["num"] > 0).astype(int)  # 0 = no disease, 1 = disease
df.to_sql("patients", admin, if_exists="replace", index=False)
print(f"Loaded {len(df)} rows and {len(df.columns)} columns into patients")