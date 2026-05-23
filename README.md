
# Industrial Poem Bot (TomanLive Publisher)

An automated Python-based Telegram bot that schedules and publishes daily poetry or text content from a local file to a specific Telegram channel at a designated time, featuring persistent atomic state tracking and a built-in web server for high-availability hosting.

## Features

- **Automated Scheduling:** Calculates the precise duration until the next execution time and schedules the message delivery daily.
- **Atomic State Persistence:** Implements robust, atomic file writing to prevent data corruption or duplicate posts across system restarts or crashes.
- **Keep-Alive Web Server:** Integrates a lightweight Flask web server to satisfy HTTP port-binding requirements on cloud platforms (e.g., Render, Railway).
- **Graceful Shutdown:** Handles termination signals cleanly (`KeyboardInterrupt`, `SystemExit`) to ensure safe process exits.

## Architecture & Project Structure

The project relies on two main external data files in the root directory:

- `main.py`: The core application engine containing the scheduling logic, Flask server, and Telegram integration.
- `content.txt`: The source file containing the text or poem to be transmitted to the channel.
- `bot_state.dat`: Automatically generated persistence file storing the last successful execution timestamp.

## Configuration

The bot is configured via environment variables and static parameters within `main.py`.

### Environment Variables
| Variable | Description | Example |
| :--- | :--- | :--- |
| `TOKEN` | Unique Telegram Bot API Token obtained from BotFather | `123456789:ABCdefGhIJKlmNoPQRsTUVwxyZ` |
| `PORT` | *(Optional)* Network port for the Flask web server (Defaults to `8080`) | `8000` |

### Code Constants
You can modify the following parameters directly inside `main.py`:
- `CHANNEL_ID`: Target Telegram channel identifier (Default: `@tomanlive`).
- `TIMEZONE`: Target timezone execution context (Default: `"Asia/Tehran"`).
- `SEND_HOUR`: Target daily hour in 24h format (Default: `21`).
- `SEND_MINUTE`: Target daily minute (Default: `00`).

## Installation & Setup

### 1. Prerequisites
Ensure you have Python 3.9+ installed along with `pip`.

### 2. Clone the Repository
```bash
git clone [https://github.com/your-username/industrial-poem-bot.git](https://github.com/your-username/industrial-poem-bot.git)
cd industrial-poem-bot

```

### 3. Install Dependencies

Install the required upstream packages:

```bash
pip install python-telegram-bot flask zoneinfo

```

### 4. Populate Source Content

Create a `content.txt` file in the root directory and insert the text to be sent:

```text
سلام! این یک متن نمونه یا چکامه برای ارسال خودکار است.

```

## Running the Application

### Local Deployment

Export the required environment variables and run the script:

```bash
export TOKEN="your_bot_token_here"
python main.py

```

### Production Cloud Deployment (e.g., Render)

1. Create a new **Web Service** on your cloud provider.
2. Connect your GitHub repository.
3. Set the **Start Command** to: `python main.py`
4. Add the `TOKEN` variable under the environment settings. The platform will automatically assign a `PORT`, which the Flask background thread will bind to for health checks.

## License

This project is open-source and available under the MIT License.

```

---
### Key points for setting up on GitHub:
1. Make sure to include the `bot_state.dat` file in the project`s `.gitignore` file so that the status of your local commits is not sent to the GitHub repository.
2. In the `your-username` part of the clone command, replace your GitHub username.
```
