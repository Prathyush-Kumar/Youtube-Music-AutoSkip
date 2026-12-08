
import customtkinter as ctk
from playwright.sync_api import sync_playwright

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class AutoSkip:
    def __init__(self, root):
        self.root = root
        self.root.title("AutoSkip - Music Controller")
        self.root.geometry("420x420")

        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

        self.running = False
        self.last_track = None
        self.last_skipped = None

        ctk.CTkLabel(
            root,
            text="AUTOSKIP",
            font=("Arial", 28, "bold")
        ).pack(pady=25)

        ctk.CTkLabel(
            root,
            text="YouTube Music Controller"
        ).pack(pady=5)

        self.duration = ctk.StringVar(value="90")

        ctk.CTkLabel(
            root,
            text="Skip after (seconds)"
        ).pack(pady=(20, 5))

        ctk.CTkEntry(
            root,
            textvariable=self.duration,
            width=120,
            justify="center"
        ).pack()

        self.status = ctk.CTkLabel(
            root,
            text="Not connected",
            text_color="orange"
        )
        self.status.pack(pady=20)

        self.song = ctk.CTkLabel(
            root,
            text="No song detected",
            font=("Arial", 15)
        )
        self.song.pack(pady=10)

        self.timer = ctk.CTkLabel(
            root,
            text="--",
            font=("Arial", 32, "bold")
        )
        self.timer.pack(pady=15)

        ctk.CTkButton(
            root,
            text="Connect YouTube Music",
            command=self.connect
        ).pack(pady=10)

        self.toggle = ctk.CTkButton(
            root,
            text="Start AutoSkip",
            command=self.start
        )
        self.toggle.pack(pady=10)

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close
        )

    def connect(self):
        try:
            if self.playwright:
                self.playwright.stop()

            self.playwright = sync_playwright().start()

            self.browser = (
                self.playwright.chromium.connect_over_cdp(
                    "http://127.0.0.1:9222"
                )
            )

            self.context = self.browser.contexts[0]

            self.page = (
                self.context.pages[0]
                if self.context.pages
                else self.context.new_page()
            )

            self.page.goto(
                "https://music.youtube.com"
            )

            self.status.configure(
                text="Connected to Edge!",
                text_color="green"
            )

        except Exception as e:
            self.status.configure(
                text=f"Connection error: {e}",
                text_color="red"
            )

    def start(self):
        if not self.page:
            self.status.configure(
                text="Connect first!",
                text_color="red"
            )
            return

        if self.page.is_closed():
            self.status.configure(
                text="Edge tab is closed!",
                text_color="red"
            )
            return

        try:
            seconds = int(self.duration.get())

            if seconds < 1:
                raise ValueError

        except ValueError:
            self.status.configure(
                text="Enter a valid duration",
                text_color="red"
            )
            return

        self.running = not self.running

        self.toggle.configure(
            text="Stop AutoSkip"
            if self.running
            else "Start AutoSkip"
        )

        if self.running:
            self.monitor()

    def monitor(self):
        if not self.running:
            return

        try:
            if not self.page or self.page.is_closed():
                self.running = False
                self.toggle.configure(text="Start AutoSkip")
                self.status.configure(
                    text="Browser closed",
                    text_color="red"
                )
                return

            data = self.page.evaluate("""
                () => {
                    const media =
                        document.querySelector('video, audio');

                    return {
                        time: media ? media.currentTime : 0,
                        paused: media ? media.paused : true,
                        track: location.href,
                        title: document.title
                    };
                }
            """)

            track = data["track"]
            current_time = data["time"]
            target = int(self.duration.get())

            if track != self.last_track:
                self.last_track = track
                self.last_skipped = None

            self.song.configure(
                text=data["title"]
            )

            if data["paused"]:
                self.timer.configure(text="Paused")

            else:
                remaining = max(
                    0,
                    target - int(current_time)
                )

                self.timer.configure(
                    text=f"{remaining} seconds left"
                )

                if (
                    current_time >= target
                    and self.last_skipped != track
                ):
                    self.last_skipped = track
                    self.next_song()

            self.status.configure(
                text="AutoSkip active",
                text_color="green"
            )

        except Exception as e:
            self.status.configure(
                text=f"Monitoring error: {e}",
                text_color="orange"
            )

        self.root.after(500, self.monitor)

    def next_song(self):
        try:
            button = self.page.locator(
                "ytmusic-player-bar #next-button"
            )

            if button.count() > 0:
                button.first.click(timeout=2000)

            else:
                self.page.get_by_role(
                    "button",
                    name="Next"
                ).click(timeout=2000)

            self.status.configure(
                text="Skipping to next song!",
                text_color="green"
            )

        except Exception as e:
            self.status.configure(
                text=f"Skip failed: {e}",
                text_color="red"
            )

    def close(self):
        self.running = False

        if self.browser:
            self.browser.close()

        if self.playwright:
            self.playwright.stop()

        self.root.destroy()


root = ctk.CTk()
app = AutoSkip(root)
root.mainloop()
