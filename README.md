TinyTG is an unofficial Telegram TDLib client for linux handhelds with PortMaster support. Designed for 640×480 screen and handheld controls.

The handheld edition of [TinyTG](https://github.com/noksjava/tinytg) continues the SPGram project, which was based on archeryfox’s [TGmuOS-LOVE](https://github.com/archeryfox/TGmuOS-LOVE) by archeryfox.

What works now:

- Chats and channels — Direct messages, groups, forum topics, comments, Saved Messages and Archived Chats.
- Messaging — Replies, reactions, editing, forwarding, deletion and "read" receipts.
- Stickers, GIFs and emoji — Sticker packs,animated stickers, saved GIFs, Telegram custom emoji.
- Search and history — Searching for hats and messages, filtering by date or media type and jumping to unread messages.
- Posts and media — Read full posts and comments, browse albums and play videos, audio and voice messages.
- Accounts and moderation — QR and phone login, account switching, profile editing and group and channel admin tools.

<table>
<tr>
<th>Chats list</th>
<th>Keyboard inside a convo</th>
</tr>
<tr>
<td><img width="480" alt="Screenshot 1" src="https://github.com/user-attachments/assets/d9f65cb7-747a-4d76-9321-7b3f3d3922c2" /></td>
<td><img width="480" alt="Screenshot 2" src="https://github.com/user-attachments/assets/9d2eb977-8619-44b3-a298-25e61e1fc0d9" /></td>
</tr>
</table>


What doesn't:

- Voice/video calls and voice/video messages: having no microphone or a camera means there's not much point in adding it to the handheld version.
- Web view and going outside the app by default.

## Manual Install

You need a handheld with PortMaster installed.

1. Download the latest release zip. Keep the installer zipped. [TinyTG handheld releases](https://github.com/Noksjava/TinyTG-h/releases)
2. Copy the ZIP to **`/userdata/roms/ports/autoinstall/`**. Create the "autoinstall" folder if needed. [PortMaster offline installs](https://portmaster.games/installation/installing-ports/#option-2-offline-installation)

<img width="920" height="342" alt="image" src="https://github.com/user-attachments/assets/67ed0135-e45a-4baf-b7e0-b6d23ed83c04" /> 

4. Start **PortMaster** on the handheld. It picks up the ZIP and installs the app automatically. Exit it, then launch the app from **Ports**. If it is missing, open **START → Game Settings → Update Gamelists** and check Ports again.

Verify the ZIP, if necessary.

## Default controls

(Button positions refer to the physical layout of the handheld)

| Button | Action |
| --- | --- |
| D-pad | Navigate and scroll. Press Down past the newest message to reach the composer. |
| Bottom face | Confirm or open. |
| Right face | Go back. |
| Top face | Open Options, including search and message actions. |
| Left face | Backspace while typing or preview a sticker or GIF in the picker. |
| START | Settings from the chat list or keyboard in a conversation. |
| SELECT | Open the Controls guide. |
| L1 / R1 | Page through messages, move the typing cursor, zoom photos or seek video. |
| R2 in a chat | Tap to jump to the last read message or hold to jump to the newest. |

To change the buttons, use **Settings → Controls → Map keys** or **Calibrate face buttons**.


If Confirm and Back feel swapped, open **Settings → Controls → Calibrate face buttons** and follow the prompts. The login screen also opens button setup with **START**. To change individual actions, use **Settings → Controls → Map keys**. Find keyboard layouts under **Settings → Language settings → Keyboard languages**. When several are enabled, use the globe key to pick one while typing.

## Media and performance

Videos download when you choose to play them. The full installer includes a video converter that prepares supported clips for the handheld, so a large file may take time before playback starts. Closing a video or audio player clears its temporary playback files. The photo cache is limited to 256 MiB, with a target local storage retention of one day. These settings are optional and can be tweaked.

If busy chats feel slow, try **Settings → Visual settings → Performance → Low memory**. That preset uses initials in place of avatars, still previews in place of inline animations, images loaded on demand and a smaller decoded texture cache. You can set those options individually too.

## Note: Security and account privacy

TinyTG collects no analytics, usage statistics or crash reports for the project. The app receives your chats through Telegram's TDLib and processes them on the handheld so it can display them. TinyTG has no server run by the project, telemetry uploader or remote access feature that would let the developer retrieve your messages, account details or session. The updater requests public release information and files from GitHub without sending Telegram account or chat data. Diagnostic logs stay on the handheld unless you choose to share them.

TDLib build security: For releases with a signed build record, the library that handles your Telegram connection and local message database is compiled from Telegram’s official source without any patches or added code. You can verify that the library in your PortMaster ZIP matches that build without compiling anything: [(TDLib build and verification instructions).](https://github.com/Noksjava/TinyTG-h-tdlib#signed-build-record)


Note: Session data stays on the handheld. TinyTG generates a random 32-byte key for each account and Telegram environment. TDLib uses it to encrypt the local database. Anyone who can copy both the database and its key can read the local data. Keep the SD card and any backups of the `conf/` folder private. [More info on TDLib database encryption](https://core.telegram.org/tdlib/docs/classtd_1_1td__api_1_1set_tdlib_parameters.html)

After Telegram confirms sign out, the app wipes that account's local database along with keys, downloads and all metadata.

# Troubleshooting

| Problem | What to check |
| --- | --- |
| TinyTG is missing from Ports | Put the unopened `TinyTG-h-PortMaster-*.zip` in `roms/ports/autoinstall/` on the storage your handheld is using. Open PortMaster again, then refresh the gamelist. |
| TinyTG opens and immediately exits | Check `telegramsp/conf/launcher.log` in your ports folder. If the log reports a missing runtime, open **Options → Runtime Manager** in PortMaster [(PortMaster runtime help)](https://portmaster.games/installation/installing-ports/#troubleshooting) |
| The app asks for API credentials | Install the full PortMaster ZIP from [GitHub Releases](https://github.com/Noksjava/TinyTG-h/releases). |
| Telegram asks for email verification | If phone login asks for an email code or another option, try QR login using Telegram on a device where you’re already signed in. |
| Confirm and Back are swapped | Open **Settings → Controls → Calibrate face buttons**. Use **Map keys** in the same menu to change individual shortcuts. |
| Busy chats stutter or media loads slowly | Try the **Low memory** preset under **Settings → Visual settings → Performance**. If a particular video stalls in **Full** mode, try **Convert only** and include `telegramsp/conf/video-playback.log` if you report it. |
| An update is missing or fails to install | Open **Settings → Updates → Check for updates** and check your connection and free space. If you’re still on an older SPgram build, install the first TinyTG-h release over it once to switch to the new update channel. If a newer build causes problems, check **Previous releases** in the same menu. |

## Wi-Fi drops

The kernel’s Wi-Fi behavior on these handhelds is abysmal. When the radio gets stuck, cycling Wi-Fi off and back on is the only thing I’ve found that reliably restores the connection.

If your firmware supports exposing radio on/off controls to ports, try **"Settings → Advanced → Wi-Fi radio"**, turn it off, wait a few seconds and turn it back on. If that option is unavailable, cycle Wi-Fi from the handheld’s system settings. If Wi-Fi is back but chats are still stuck, try **"Reconnect to Telegram"** in the same menu.

## Reporting a problem

Include the package version shown in Settings, your device/firmware version and the steps that trigger the problem. Share the relevant log lines with phone numbers, account details and private messages removed: [(report an issue).](https://github.com/Noksjava/TinyTG-h/issues)


## Future plans

- Add support for more PortMaster devices and eventually make the client work on every device PortMaster supports, hopefully with help from owners who can test on real hardware. (If you'd like to test, open an issue with your handheld model, hardware details and firmware version [here.](https://github.com/Noksjava/TinyTG-h/issues)
- Everyday improvements: Keep refining chat navigation, typing, search and media playback. Add more features from bigger official TG clients, improve startup and responsiveness on low memory devices, use tester feedback to guide the next round of features.

## License and credits

TinyTG is distributed under the MIT License. Bundled components carry their own license notices.
