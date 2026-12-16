import toga
from toga.style import Pack
from toga.style.pack import COLUMN, ROW
import asyncio
from rename_audio import rename_audio


class FolderSelectorApp(toga.App):
    
    dir_path = None  # Class-level variable to store the selected folder path
    
    def startup(self):
        # Displays folder path
        self.folder_label = toga.Label(
            "No folder selected",
            style=Pack(margin=(0, 0, 10, 0)),
        )
        
        # Displays track list
        self.track_label = toga.Label(
            "Tracks:",
            style=Pack(margin=(0, 0, 10, 0)),
        )

        # Button wired to an async handler
        select_button = toga.Button(
            "Choose Folder...",
            on_press=self.open_folder_dialog,
            style=Pack(margin=5),
        )
        
        # Button wired to an async handler
        rename_button = toga.Button(
            "Lookup and Rename Audio Files...",
            on_press=self.rename_audio_files,
            style=Pack(margin=5),
        )

        # Main box to hold the widgets
        main_box = toga.Box(
            children=[self.folder_label, self.track_label, select_button, rename_button],
            style=Pack(direction=COLUMN, margin=20),
        )

        self.main_window = toga.MainWindow(title=self.formal_name)
        self.main_window.content = main_box
        self.main_window.show()

    async def open_folder_dialog(self, widget):
        # Create and await the native folder selection dialog
        dialog = toga.SelectFolderDialog(
            title="Select a Folder",
            # Optional: initial_directory="/path/to/start"
            # Optional: multiple_select=True
        )
        selected_path = await self.main_window.dialog(dialog)
        print(f"SELECTED FOLDER: {selected_path}")  # Log the selected path

        # selected_path is a pathlib.Path object, or None if canceled
        if selected_path is not None:
            self.folder_label.text = f"Selected: {selected_path}"
            
            self.dir_path = selected_path  # Convert to string for compatibility with rename_audio
            
            for item in selected_path.iterdir():    
                print(f"ITEM: {item.name}")
            
            #TODO: This should be refactored into a function.
            self.track_label.text = "Tracks:\n" + "\n".join(item.name for item in selected_path.iterdir() if item.is_file())
        else:
            self.folder_label.text = "Selection canceled."

    async def rename_audio_files(self, folder_path):
        print(f"Renaming audio files in: {self.dir_path}")

        # Run the async rename_audio function in the event loop 
        await rename_audio(str(self.dir_path))
        # Update the track label after renaming
        
        #TODO: This should be refactored into a function.
        self.track_label.text = "Tracks:\n" + "\n".join(item.name for item in self.dir_path.iterdir() if item.is_file())
        
def main():
    return FolderSelectorApp("Audio File Rename Service", "org.example.audiorenameservice")


if __name__ == "__main__":
    main().main_loop()
