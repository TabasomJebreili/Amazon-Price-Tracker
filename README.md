# Amazon Price Tracker

A simple Python script to track the price of a product on Amazon and get notified via email when the price drops below a target value.

## Features

- Scrapes current price and product details from an Amazon product page
- Sends an email alert if the price goes below your set threshold
- Uses environment variables for email credentials (no hardcoded passwords)

## Setup

1. **Clone the repository**

2. **Create a `.env` file** in the project directory:
    ```
    EMAIL=your_email@gmail.com
    PASSWORD=your_app_password
    ```

   > **Tip:** For Gmail, generate an [App Password](https://support.google.com/accounts/answer/185833) (not your main password).

3. **Update `amazon_url` and target price** in the script as needed.

4. **Install requirements:**
    ```bash
    pip install -r requirements.txt
    ```

5. **Run the script:**
    ```bash
    python main.py
    ```

## Requirements

- Python 3.8+
- requests
- beautifulsoup4
- python-dotenv

## Notes

- For regular price checking, use a task scheduler (cron/Windows Task Scheduler).
- Amazon can change their HTML structure, so selectors might need updates.
- Never share your `.env` file or credentials.

## License

MIT

---

**Happy bargain hunting!**
