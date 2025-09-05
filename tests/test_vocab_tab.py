import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from tabs.vocab_tab import get_page_desc, restart_vocab_study_chatbot, handle_vocab, create_vocab_tab

class TestVocabTab(unittest.TestCase):

    def setUp(self):
        """Set up test fixtures, if any."""
        # Mock the VocabAgent
        self.patcher = patch('tabs.vocab_tab.VocabAgent')
        self.mock_vocab_agent_class = self.patcher.start()
        self.mock_vocab_agent_instance = self.mock_vocab_agent_class.return_value
        
        # Mock gradio
        self.patcher_gr = patch('tabs.vocab_tab.gr')
        self.mock_gr = self.patcher_gr.start()

    def tearDown(self):
        """Tear down test fixtures, if any."""
        self.patcher.stop()
        self.patcher_gr.stop()

    def test_get_page_desc_success(self):
        """Test get_page_desc with an existing file."""
        with patch('builtins.open', unittest.mock.mock_open(read_data='Test description')) as mock_file:
            description = get_page_desc('test_feature')
            self.assertEqual(description, 'Test description')
            mock_file.assert_called_once_with('content/page/test_feature.md', 'r', encoding='utf-8')

    def test_get_page_desc_file_not_found(self):
        """Test get_page_desc when the file is not found."""
        with patch('builtins.open', side_effect=FileNotFoundError):
            description = get_page_desc('non_existent_feature')
            self.assertEqual(description, '词汇学习介绍文件未找到。')

    def test_restart_vocab_study_chatbot(self):
        """Test the restart_vocab_study_chatbot function."""
        self.mock_vocab_agent_instance.chat_with_history.return_value = "Bot message"
        
        result = restart_vocab_study_chatbot()
        
        self.mock_vocab_agent_instance.restart_session.assert_called_once()
        self.mock_vocab_agent_instance.chat_with_history.assert_called_once_with("Let's do it")
        self.mock_gr.Chatbot.assert_called_once_with(
            value=[("Let's do it", "Bot message")],
            height=800
        )
        self.assertEqual(result, self.mock_gr.Chatbot.return_value)

    def test_handle_vocab(self):
        """Test the handle_vocab function."""
        self.mock_vocab_agent_instance.chat_with_history.return_value = "Bot response"
        
        response = handle_vocab("User input", [])
        
        self.mock_vocab_agent_instance.chat_with_history.assert_called_once_with("User input")
        self.assertEqual(response, "Bot response")

    @patch('tabs.vocab_tab.get_page_desc')
    def test_create_vocab_tab(self, mock_get_page_desc):
        """Test the create_vocab_tab function."""
        mock_get_page_desc.return_value = "Page description"
        
        create_vocab_tab()
        
        self.mock_gr.Tab.assert_called_once_with("单词")
        self.mock_gr.Markdown.assert_any_call("## 闯关背单词")
        self.mock_gr.Markdown.assert_any_call("Page description")
        self.mock_gr.Chatbot.assert_called_once_with(
            placeholder="<strong>你的英语私教 DjangoPeng</strong><br><br>开始学习新单词吧！",
            height=800,
        )
        self.mock_gr.ClearButton.assert_called_once_with(value="下一关")
        
        # Check that the click event is connected
        mock_clear_button_instance = self.mock_gr.ClearButton.return_value
        mock_clear_button_instance.click.assert_called_once()
        
        self.mock_gr.ChatInterface.assert_called_once()

if __name__ == '__main__':
    unittest.main()
