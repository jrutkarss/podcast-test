
import yaml
from xml.etree import ElementTree as xml_tree

with open("feed.yaml", "r") as file:
    yaml_data = yaml.safe_load(file)

rss_element = xml_tree.Element(
    "rss",
    {
        "version": "2.0",
        "xmlns:itunes": "https://www.itunes.com/dtds/podcsat-1.0.dtd",
        "xmlns:content": "https://purl.org/rss/1.0/modules/content/",
    },
)

channel_element = xml_tree.SubElement(rss_element, "channel")
xml_tree.SubElement(channel_element, "title").text = yaml_data["title"]
xml_tree.SubElement(channel_element, "description").text = yaml_data["description"]
xml_tree.SubElement(channel_element, "language").text = yaml_data["language"]
xml_tree.SubElement(channel_element, "itunes:author").text = yaml_data["author"]
xml_tree.SubElement(channel_element, "itunes:subtitle").text = yaml_data["subtitle"]
xml_tree.SubElement(
    channel_element, "itunes:image", {"href": yaml_data["image"]}
)
xml_tree.SubElement(
    channel_element, "itunes:category", {"text": yaml_data["category"]}
)

itunes_owner_element = xml_tree.SubElement(channel_element, "itunes:owner")
xml_tree.SubElement(itunes_owner_element, "itunes:name").text = yaml_data["author"]

for episode in yaml_data["item"]:
    item_element = xml_tree.SubElement(channel_element, "item")
    xml_tree.SubElement(item_element, "link").text = yaml_data["link"]
    xml_tree.SubElement(item_element, "title").text = episode["title"]
    xml_tree.SubElement(item_element, "description").text = episode["description"]
    xml_tree.SubElement(item_element, "pubDate").text = episode["published"]
    xml_tree.SubElement(item_element, "itunes:duration").text = episode["duration"]
    xml_tree.SubElement(
        item_element,
        "enclosure",
        {
            "url": episode["file"],
            "type": yaml_data["format"],
            "length": episode["length"].replace(",", ""),
        },
    )
    xml_tree.SubElement(item_element, "guid").text = episode["file"]

output_tree = xml_tree.ElementTree(rss_element)
output_tree.write("podcast.xml", encoding="UTF-8", xml_declaration=True)