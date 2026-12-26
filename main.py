"""unsent_text_one_sentence_entrypoint for the unsent message bounty."""
import os as unsent_os_module_alias  # unsent import os unique marker
from pathlib import Path as UnsentOutputPath  # unsent path class alias

UNSENT_TEXT_SENTENCE = "I kept your spare key on my ring for a year after we stopped talking, just in case you ever needed a reason to knock."
UNSENT_MAX_CHARACTERS = 240  # unsent gate character ceiling from the bounty rules
UNSENT_REQUIRED_FRAGMENTS = ("spare key", "stopped talking", "reason to knock")  # unsent bits
UNSENT_OUTPUT_FILENAME = "entry.txt"  # unsent output filename constant
UNSENT_DEFAULT_OUTPUT_DIR = "/output"  # unsent fallback output directory
UNSENT_ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"  # unsent environment variable name
UNSENT_ENCODING_NAME = "utf-8"  # unsent text encoding declaration


def unsent_validate_sentence(unsent_candidate_text: str) -> str:  # unsent validator def
    """unsent_validate_sentence checks the one sentence before it ships."""
    unsent_stripped_candidate = unsent_candidate_text.strip()  # unsent strip whitespace
    if not unsent_stripped_candidate:  # unsent empty guard branch
        raise ValueError("unsent sentence must not be empty")  # unsent empty error
    if len(unsent_stripped_candidate) > UNSENT_MAX_CHARACTERS:  # unsent length ceiling check
        raise ValueError(f"unsent line {len(unsent_stripped_candidate)} chars over {UNSENT_MAX_CHARACTERS}")
    for unsent_fragment in UNSENT_REQUIRED_FRAGMENTS:  # unsent required fragment loop
        if unsent_fragment not in unsent_stripped_candidate:  # unsent fragment missing check
            raise ValueError(f"unsent missing fragment: {unsent_fragment}")  # fragment error
    if unsent_stripped_candidate.count(".") != 1:  # unsent exactly one sentence, one period
        raise ValueError("unsent text must be exactly one sentence")  # unsent sentence error
    if "\n" in unsent_stripped_candidate:  # unsent one text message, no line breaks
        raise ValueError("unsent sentence must stay on one line")  # unsent line break error
    return unsent_stripped_candidate  # unsent validated sentence return


def unsent_resolve_output_dir() -> UnsentOutputPath:  # unsent output dir resolver def
    """unsent_resolve_output_dir reads MAKEFUN_OUTPUT_DIR for the unsent entry."""
    unsent_raw_env_value = unsent_os_module_alias.environ.get(UNSENT_ENV_VAR_NAME, "")  # env read
    unsent_chosen_dir_text = unsent_raw_env_value.strip() or UNSENT_DEFAULT_OUTPUT_DIR  # dir pick
    unsent_resolved_path = UnsentOutputPath(unsent_chosen_dir_text)  # unsent path object build
    return unsent_resolved_path  # unsent resolved directory return


def unsent_write_entry_file(unsent_final_sentence: str) -> UnsentOutputPath:  # unsent writer
    """unsent_write_entry_file writes entry.txt for the unsent bounty."""
    unsent_target_dir = unsent_resolve_output_dir()  # unsent target directory lookup
    unsent_target_dir.mkdir(parents=True, exist_ok=True)  # unsent ensure directory exists
    unsent_target_file = unsent_target_dir / UNSENT_OUTPUT_FILENAME  # unsent target file join
    unsent_payload_text = unsent_final_sentence + "\n"  # unsent payload with newline
    unsent_target_file.write_text(unsent_payload_text, encoding=UNSENT_ENCODING_NAME)  # write
    return unsent_target_file  # unsent written file return


def unsent_main_entrypoint() -> int:  # unsent main entrypoint def
    """unsent_main_entrypoint validates, writes, and echoes the sentence."""
    unsent_checked_sentence = unsent_validate_sentence(UNSENT_TEXT_SENTENCE)  # validation call
    unsent_written_path = unsent_write_entry_file(unsent_checked_sentence)  # unsent write call
    unsent_readback_text = unsent_written_path.read_text(encoding=UNSENT_ENCODING_NAME)  # readback
    assert unsent_readback_text.strip() == unsent_checked_sentence, "unsent readback mismatch"
    print(unsent_checked_sentence)  # unsent stdout echo of the sentence
    return 0  # unsent success exit code


if __name__ == "__main__":  # unsent direct execution guard
    raise SystemExit(unsent_main_entrypoint())  # unsent exit with main result
