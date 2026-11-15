from textual import events
from textual.widgets import Input

__all__ = ["MultiLinkInput"]


class MultiLinkInput(Input):
    """支持多链接粘贴的输入框控件（自动将换行符及多余空白替换为单个空格）"""

    def _clean_text(self, text: str) -> str:
        parts = text.split()
        if not parts:
            return ""
        result = " ".join(parts)
        if text.startswith((" ", "\t")) and not result.startswith(" "):
            result = " " + result
        if text.endswith((" ", "\t")) and not result.endswith(" "):
            result = result + " "
        return result

    def _on_paste(self, event: events.Paste) -> None:
        if event.text:
            cleaned = self._clean_text(event.text)
            selection = self.selection
            if selection.is_empty:
                cursor = self.cursor_position
                if cursor > 0 and cursor <= len(self.value):
                    if not self.value[cursor - 1].isspace() and not cleaned.startswith(" "):
                        cleaned = " " + cleaned
                self.insert_text_at_cursor(cleaned)
            else:
                self.replace(cleaned, *selection)
        event.prevent_default()
        event.stop()

    def action_paste(self) -> None:
        clipboard = self.app.clipboard
        if clipboard:
            cleaned = self._clean_text(clipboard)
            selection = self.selection
            if selection.is_empty:
                cursor = self.cursor_position
                if cursor > 0 and cursor <= len(self.value):
                    if not self.value[cursor - 1].isspace() and not cleaned.startswith(" "):
                        cleaned = " " + cleaned
                self.insert_text_at_cursor(cleaned)
            else:
                self.replace(cleaned, *selection)
