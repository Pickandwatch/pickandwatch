"""Charte « Noël » : la mise en page papier habituelle, rouge sapin de Noël à la place de l'orange."""
OR_, ROUGE = '#F06A2F', '#C8102E'


def noelify(html: str) -> str:
    return html.replace(OR_, ROUGE).replace(OR_.lower(), ROUGE)
