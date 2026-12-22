# enigma classes
import dataclasses


# Ref:https://www.cryptomuseum.com/crypto/enigma/wiring.htm

@dataclasses.dataclass
class Rotor:
    """A representation of an Enigma wiring to a letter ring."""
    # WHAT DOES A ROTOR NEED TO STORE?
    # WHAT DOES IT NEED TO DO?
    name: str
    """How to refer to the rotor settings."""
    input_letters: str
    """Input letter sequence."""
    output_letters: str
    """Output letter sequence."""
    notch: str
    """Default starting point."""
    turnover: str
    """After this the next rotor increments."""

    def validate(self):
        # Only letters
        if not str.isalpha(self.input_letters):
            raise ValueError("Input must be letters.")
        if not str.isalpha(self.output_letters):
            raise ValueError("Output must be letters.")

        # All letters
        if len(self.input_letters) != 26:
            raise ValueError("Input must have all letters of the alphabet.")
        if len(self.output_letters) != 26:
            raise ValueError("Output must have all letters of the alphabet.")

        # No duplicates
        for index, letter in enumerate(self.input_letters):
            first_index = self.input_letters.index(letter)
            if index != first_index:
                raise ValueError(f"Input letter '{letter}' found twice, first at index {first_index} and at index {index}")

        if len(set(self.input_letters)) != len(self.input_letters):
            raise ValueError("Input letters must be unique.")
        if len(set(self.output_letters)) != len(self.output_letters):
            raise ValueError("Output letters must be unique.")

        # Encode to a different letter
        for index, (input_letter, output_letter) in enumerate(
                zip(self.input_letters, self.output_letters),
        ):
            if input_letter.casefold() == output_letter.casefold():
                raise ValueError(
                    f"The input and output letter '{input_letter}' at index {index} "
                    f"must not be the same.",
                )


rotor_1 = Rotor(
    name='I',
    input_letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ',
    output_letters='LPGSZMHAEOQKVXRFYBUTNICJDW',
    notch='G',
    turnover='Z',
)
rotor_2 = Rotor(
    name='II',
    input_letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ',
    output_letters='SLVGBTFXJQOHEWIRZYAMKPCNDU',
    notch='G',
    turnover='Z',
)
rotor_3 = Rotor(
    name='III',
    input_letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ',
    output_letters='CJGDPSHKTURAWZXFMYNQOBVLIE',
    notch='G',
    turnover='Z',
)


rotor_invalid = Rotor(
    name='III',
    input_letters='ABCDEFGHIJKLMNOPQRSTUVWXYA',
    output_letters='CJGDPSHKTURAWZXFMYNQOBVLIE',
    notch='G',
    turnover='Z',
)
rotor_invalid.validate()
