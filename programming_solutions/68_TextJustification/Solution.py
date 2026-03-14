from typing import List

class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        current_line_words_total_length = 0
        words_on_current_line = []
        number_of_words = len(words)
        result = []

        for i, word in enumerate(words):
            current_line_words_total_length += len(word)
            words_on_current_line.append(word)
            # Check if we need to break line after this word
            is_last_word = i == number_of_words - 1
            to_break_line = is_last_word or (current_line_words_total_length + len(words_on_current_line) + len(words[i+1]) > maxWidth)
            if not to_break_line:
                continue
            # Make new line
            if is_last_word:
                line = ' '.join(words_on_current_line)
                padding_needed = maxWidth - len(line)
                line += ' ' * padding_needed
            else:
                line = ''
                padding_needed = maxWidth - current_line_words_total_length
                is_single_word_on_line = len(words_on_current_line) == 1
                if is_single_word_on_line:
                    line = words_on_current_line[0] + ' ' * padding_needed
                else:
                    number_of_slots_for_padding = len(words_on_current_line) - 1
                    padding_per_slot = padding_needed // number_of_slots_for_padding
                    extra_padding_needed = padding_needed % number_of_slots_for_padding
                    required_padding = ' ' * padding_per_slot
                    for j, line_word in enumerate(words_on_current_line):
                        line += line_word
                        if j < len(words_on_current_line) - 1:
                            line += required_padding
                            if j < extra_padding_needed:
                                line += ' '
            result.append(line)

            # Clear current line length for next line
            current_line_words_total_length = 0
            words_on_current_line = []

        return result