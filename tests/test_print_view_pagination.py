from html.parser import HTMLParser


class GridParser(HTMLParser):
    """Parses the server-rendered grid structure.

    Print-page grouping is done client-side at print time; the server renders
    all cards in a single flat row inside #devicesGrid.
    """

    def __init__(self):
        super().__init__()
        self._in_devices_grid = False
        self._depth = 0
        self.total_card_count = 0
        self.print_page_count = 0

    def handle_starttag(self, tag, attrs):
        if tag != "div":
            return

        attrs_dict = dict(attrs)
        classes = set(attrs_dict.get("class", "").split())
        id_ = attrs_dict.get("id", "")

        if id_ == "devicesGrid":
            self._in_devices_grid = True
            self._depth = 0

        if self._in_devices_grid:
            self._depth += 1
            if "device-card-col" in classes:
                self.total_card_count += 1
            if "print-page" in classes:
                self.print_page_count += 1

    def handle_endtag(self, tag):
        if tag != "div" or not self._in_devices_grid:
            return
        self._depth -= 1
        if self._depth <= 0:
            self._in_devices_grid = False


def _build_test_csv(total_rows):
    header = "Product,Type,MAC,Pairing Code,Description,QR\n"
    rows = [header]
    for i in range(total_rows):
        rows.append(
            f"Product {i},Switch,00:11:22:33:44:{i:02X},{10000000000 + i},Device {i},test-qr-{i}\n"
        )
    return "".join(rows)


def test_print_view_renders_all_cards_in_flat_grid(client, matter_data_path):
    """Grid cards are rendered in a single flat row; print-page grouping is
    done client-side at print time, so no .print-page divs should appear in
    the server-rendered HTML."""
    matter_data_path(_build_test_csv(36))

    response = client.get("/")
    assert response.status_code == 200

    parser = GridParser()
    parser.feed(response.data.decode("utf-8"))

    assert parser.total_card_count == 36
    assert parser.print_page_count == 0
