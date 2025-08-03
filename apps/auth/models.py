users_query = """
        CREATE TABLE IF NOT EXISTS users
        (
            id           SERIAL PRIMARY KEY,
            full_name    VARCHAR(128) NOT NULL,
            phone_number VARCHAR(13)  NOT NULL,
            password     VARCHAR(128) NOT NULL,
            is_active    BOOLEAN   DEFAULT FALSE,
            is_login     BOOLEAN   DEFAULT FALSE,
            created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) \
        """


codes_query = """
        CREATE TABLE IF NOT EXISTS codes
        (
            id           SERIAL PRIMARY KEY,
            phone_number VARCHAR(13)  NOT NULL,
            sms_code VARCHAR(6),
            created_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) \
        """