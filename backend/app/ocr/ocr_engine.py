from paddleocr import PaddleOCR

ocr = PaddleOCR(
    use_angle_cls=True,
    lang="en"
)


class OCREngine:

    def extract_text(self, image):

        result = ocr.ocr(
            image,
            cls=True
        )

        extracted_text = []

        if result:

            for line in result:

                if line:

                    for word in line:

                        text = word[1][0]

                        extracted_text.append(
                            text
                        )

        return extracted_text