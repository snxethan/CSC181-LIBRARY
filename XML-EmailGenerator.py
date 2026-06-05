from pathlib import Path
import xml.etree.ElementTree as ET
# et is also my initials, pretty cool if you think about it, just like this freaking cool-kid script


EMAIL_TEMPLATE = """Subject: Your Order Confirmation - Order #{order_number}

To: {full_name} <{email}>

Hi {first_name},

Thank you for your recent order from NeuShop. Here is a summary of your purchase:

	Order Number: {order_number}
	Item: {item}
	Order Total: ${order_total:.2f}
	Estimated Delivery: {delivery_date}

If you have any questions about your order, reply to this email or contact
us at support@NeuShop.com. Please have your order number ready when you reach out.

Thanks again for shopping with us, {first_name}. We hope you enjoy your {item}!

Best,
The NeuShop Team
"""


def read_customers(xml_path: Path):
	tree = ET.parse(xml_path) # parse the XML file and create an ElementTree object
	root = tree.getroot() # get the root element of the XML document

# loop through each customer and get da information
	for customer in root.findall("customer"):
		order_number = customer.findtext("order_number", default="").strip()
		first_name = customer.findtext("first_name", default="").strip()
		last_name = customer.findtext("last_name", default="").strip()
		email = customer.findtext("email", default="").strip()
		item = customer.findtext("item", default="").strip()
		order_total_text = customer.findtext("order_total", default="0").strip()
		delivery_date = customer.findtext("delivery_date", default="").strip()

# crete a dict with the customer info and yield it to the caller
		yield {
			"order_number": order_number,
			"first_name": first_name,
			"last_name": last_name,
			"full_name": "{0} {1}".format(first_name, last_name).strip(),
			"email": email,
			"item": item,
			"order_total": float(order_total_text),
			"delivery_date": delivery_date,
		}


def generate_emails():
	script_dir = Path(__file__).resolve().parent
	xml_path = script_dir / "customers.xml"
	output_dir = script_dir / "emails"
	output_dir.mkdir(exist_ok=True) # create the output dir if it doesnt exist

# loop through each customer and generate the email text, then save it to a file
	for customer in read_customers(xml_path):
		filename = "order_{0}.txt".format(customer["order_number"])
		output_path = output_dir / filename

		email_text = EMAIL_TEMPLATE.format(
			order_number=customer["order_number"],
			first_name=customer["first_name"],
			last_name=customer["last_name"],
			full_name=customer["full_name"],
			email=customer["email"],
			item=customer["item"],
			order_total=customer["order_total"],
			delivery_date=customer["delivery_date"],
		)

		output_path.write_text(email_text)
		# display each email created in term (term is short for terminal, cool kid slang)
		print("Created: emails/{0}".format(filename))


generate_emails()

