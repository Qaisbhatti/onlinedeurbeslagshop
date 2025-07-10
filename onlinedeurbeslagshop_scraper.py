import os
import json
import requests
import pandas as pd
from bs4 import BeautifulSoup
from pexecute.thread import ThreadLoom


def flatten_json():

    def flatten(json_data):
        updated_json_list = []

        if type(json_data) == list:
            for json_object in json_data:
                to_be_flat_dict = {}

                for d_k, d_v in json_object.items():
                    if type(d_v) == dict:
                        to_be_flat_dict.update(dict_flatten_json(d_k, d_v))

                    elif type(d_v) == list:
                        to_be_flat_dict.update(list_flatten_json(d_k, d_v))

                    else:
                        to_be_flat_dict[d_k] = d_v

                updated_json_list.append(to_be_flat_dict)

        elif type(json_data) == dict:
            to_be_flat_dict = {}
            for d_k, d_v in json_data.items():
                if type(d_v) == dict:
                    data = dict_flatten_json(d_k, d_v)
                    to_be_flat_dict.update(data)

                elif type(d_v) == list:
                    to_be_flat_dict.update(list_flatten_json(d_k, d_v))

                else:
                    to_be_flat_dict[d_k] = d_v

            updated_json_list.append(to_be_flat_dict)

        else:
            pass

        return updated_json_list


    def dict_flatten_json(dict_key, dict_value, c_str=None):
        dictionary_fun_dict = {}

        for d_k, d_v in dict_value.items():
            if type(d_v) == dict:
                if c_str:
                    dictionary_fun_dict.update(
                        dict_flatten_json(d_k, d_v, c_str=str(c_str) + str(dict_key))
                    )
                else:
                    dictionary_fun_dict.update(
                        dict_flatten_json(d_k, d_v, c_str=str(dict_key))
                    )

            if type(d_v) == list:
                if c_str:
                    dictionary_fun_dict.update(
                        list_flatten_json(d_k, d_v, c_str=str(c_str) + str(dict_key))
                    )
                else:
                    dictionary_fun_dict.update(
                        list_flatten_json(d_k, d_v, c_str=str(dict_key))
                    )

            else:
                if c_str:
                    dictionary_fun_dict[
                        str(c_str) + "_" + str(dict_key) + "_" + str(d_k)
                    ] = d_v

                else:
                    dictionary_fun_dict[str(dict_key) + "_" + str(d_k)] = d_v

        return dictionary_fun_dict


    def list_flatten_json(d_k, d_v, c_str=None):
        list_fun_dict = {}

        for lst_index, lst_obj in enumerate(d_v):
            if type(lst_obj) == dict:
                if c_str:
                    list_fun_dict.update(
                        dict_flatten_json(lst_index, lst_obj, c_str=c_str + d_k)
                    )
                else:
                    list_fun_dict.update(
                        dict_flatten_json(lst_index, lst_obj, c_str=str(d_k))
                    )

            elif type(lst_obj) == list:
                if c_str:
                    list_fun_dict.update(
                        list_flatten_json(d_k, d_v, c_str=str(c_str) + str(d_k))
                    )
                else:
                    list_fun_dict.update(list_flatten_json(d_k, d_v, c_str=str(d_k)))

            else:
                if c_str:
                    list_fun_dict[
                        str(c_str) + "_" + str(d_k) + "_" + str(lst_index)
                    ] = lst_obj
                else:
                    list_fun_dict[str(d_k) + "_" + str(lst_index)] = lst_obj

        return list_fun_dict


    def convert_json_to_csv(json_data, csv_filename):
        try:
            flattened_data = flatten(json_data)

        except Exception as e:
            print("Error occurred while flattening JSON:", str(e))

        try:
            df = pd.DataFrame(flattened_data)
            df.to_csv(csv_filename, index=False, encoding="utf-8")
        except:
            print("Error occurred while writing CSV file.")


    read_json = json.load(open('onlinedeurbeslagshop_data.json'))
    flatten(read_json)
    convert_json_to_csv(read_json,'onlinedeurbeslagshop_data.csv')

    df = pd.read_csv("onlinedeurbeslagshop_data.csv")
    df.to_excel("onlinedeurbeslagshop_data.xlsx", index=False)


def divide_list(lst, n):

    sublist_length = len(lst) // n

    num_larger_sublists = len(lst) % n

    start = 0
    end = sublist_length

    sublists = []

    for i in range(n):
        if i < num_larger_sublists:
            end += 1

        sublists.append(lst[start:end])
        start = end
        end += sublist_length

    return sublists


def pagination(category_url):

    product_urls_list = []
    page_count = 1
    while True:
        cookies = {
            'sbjs_migrations': '1418474375998%3D1',
            'sbjs_current_add': 'fd%3D2024-12-30%2013%3A59%3A13%7C%7C%7Cep%3Dhttps%3A%2F%2Fwww.onlinedeurbeslagshop.nl%2Fp%2Fodshop-deurkruk-modern-haaks-op-rond-rozet-rvs%2F%7C%7C%7Crf%3D%28none%29',
            'sbjs_first_add': 'fd%3D2024-12-30%2013%3A59%3A13%7C%7C%7Cep%3Dhttps%3A%2F%2Fwww.onlinedeurbeslagshop.nl%2Fp%2Fodshop-deurkruk-modern-haaks-op-rond-rozet-rvs%2F%7C%7C%7Crf%3D%28none%29',
            'sbjs_current': 'typ%3Dtypein%7C%7C%7Csrc%3D%28direct%29%7C%7C%7Cmdm%3D%28none%29%7C%7C%7Ccmp%3D%28none%29%7C%7C%7Ccnt%3D%28none%29%7C%7C%7Ctrm%3D%28none%29%7C%7C%7Cid%3D%28none%29%7C%7C%7Cplt%3D%28none%29%7C%7C%7Cfmt%3D%28none%29%7C%7C%7Ctct%3D%28none%29',
            'sbjs_first': 'typ%3Dtypein%7C%7C%7Csrc%3D%28direct%29%7C%7C%7Cmdm%3D%28none%29%7C%7C%7Ccmp%3D%28none%29%7C%7C%7Ccnt%3D%28none%29%7C%7C%7Ctrm%3D%28none%29%7C%7C%7Cid%3D%28none%29%7C%7C%7Cplt%3D%28none%29%7C%7C%7Cfmt%3D%28none%29%7C%7C%7Ctct%3D%28none%29',
            'viewed_products': '265597',
            'hello_retail_id': '6772a732c7506829baa8f4f4',
            'sqzllocal': 'sqzl6772a733000004569024',
            '_ga': 'GA1.1.1743125280.1735567157',
            'FPID': 'FPID2.2.UHaholWNa3gkRmC5str5EGdScYwsa2jnbMrjGJRm0p4%3D.1735567157',
            '_gtmeec': 'e30%3D',
            '_fbp': 'fb.1.1735567158123.1365719055',
            'CookieConsent': '{stamp:%276VaSEE6fw0C2w5WVIS5/OPDLpEFismkXUScYoKyf8Ett4plIFbmwZA==%27%2Cnecessary:true%2Cpreferences:true%2Cstatistics:true%2Cmarketing:true%2Cmethod:%27explicit%27%2Cver:1%2Cutc:1735567177983%2Cregion:%27pk%27}',
            'client_bslstaid': '19239',
            'FPAU': '1.2.1211704414.1735567179',
            '_pin_unauth': 'dWlkPVkyVTFaVEJpTWpVdE9Ua3dZaTAwT1RnNUxUazVPVFl0TUdRellqQTRPRGN4TXpreA',
            'sqzl_disable_personalization_2': '1',
            'sqzl_vw': '%7B%221%22%3A%7B%22c%22%3A1%2C%22ex%22%3A1738181133%7D%2C%222%22%3A%7B%22c%22%3A1%2C%22ex%22%3A1738159157%7D%7D',
            'sqzl_disable_personalization_1': '1',
            'sbjs_udata': 'vst%3D3%7C%7C%7Cuip%3D%28none%29%7C%7C%7Cuag%3DMozilla%2F5.0%20%28Windows%20NT%2010.0%3B%20Win64%3B%20x64%29%20AppleWebKit%2F537.36%20%28KHTML%2C%20like%20Gecko%29%20Chrome%2F131.0.0.0%20Safari%2F537.36',
            'sbjs_session': 'pgs%3D1%7C%7C%7Ccpg%3Dhttps%3A%2F%2Fwww.onlinedeurbeslagshop.nl%2Fp%2Fodshop-deurkruk-modern-haaks-op-rond-rozet-rvs%2F',
            '__kla_id': 'eyJjaWQiOiJNalV6TkRZNE9EWXROakF5TnkwME5HSXdMVGt3TlRVdFlqZzBaVEJoTVdKak5qQXoiLCIkcmVmZXJyZXIiOnsidHMiOjE3MzU1NjcxNTQsInZhbHVlIjoiIiwiZmlyc3RfcGFnZSI6Imh0dHBzOi8vd3d3Lm9ubGluZWRldXJiZXNsYWdzaG9wLm5sL3Avb2RzaG9wLWRldXJrcnVrLW1vZGVybi1oYWFrcy1vcC1yb25kLXJvemV0LXJ2cy8ifSwiJGxhc3RfcmVmZXJyZXIiOnsidHMiOjE3MzU2NDA5NjYsInZhbHVlIjoiIiwiZmlyc3RfcGFnZSI6Imh0dHBzOi8vd3d3Lm9ubGluZWRldXJiZXNsYWdzaG9wLm5sL3Avb2RzaG9wLWRldXJrcnVrLW1vZGVybi1oYWFrcy1vcC1yb25kLXJvemV0LXJ2cy8ifX0=',
            'FPGSID': '1.1735640973.1735640973.G-DR5RN60R3Q.GwpTetAeX3RS9xpFQlakng',
            '_clck': 's7x35q%7C2%7Cfs6%7C0%7C1825',
            'FPLC': 'hsPKShm4vzZNzXlLK50DQNX5AfG5BtKWgLwQxXGcCoBR0HU2pwyjU7PKeqy0wTk3GCPVUPIY%2FWe5uOebovAvLqbUrzSd%2Fs%2BPx%2BlWKmuLrptY0f9A9Ax4fq5KpcGziA%3D%3D',
            '_uetsid': '4f3f0c10c6b611ef970e49d897d5aa73',
            '_uetvid': '4f3f2840c6b611efb8b951fee76eb3a8',
            'sqzl_session_id': '6773c792000001304581%7C1735640978.438',
            'client_bslstmatch': 'true-1735642778510',
            'client_bslstsid': '416801376-1735642778527',
            'client_bslstuid': 'B102093167.1735567178594-1782296978530',
            '_ga_DR5RN60R3Q': 'GS1.1.1735640970.3.1.1735641067.0.0.694769648',
        }

        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-US,en;q=0.9',
            'cache-control': 'max-age=0',
            'priority': 'u=0, i',
            'sec-ch-ua': '"Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
        }

        response = requests.get(
            f'{category_url}?_paged={page_count}',
            cookies=cookies,
            headers=headers,
        )
        print(response, f"Page_count : {page_count}")
        soup = BeautifulSoup(response.text, 'html.parser')

        fetch_all_product_urls = soup.find_all("a",{"class":"btn link-overlay"})
        for product_url in fetch_all_product_urls:
            if product_url['href'] not in product_urls_list:
                product_urls_list.append(product_url['href'])


        page_count += 1

        if len(fetch_all_product_urls) == 0:
            break

    return product_urls_list


def fetch_data(urls, idx):

    properties_list = []

    for url in urls:

        cookies = {
            'sbjs_migrations': '1418474375998%3D1',
            'sbjs_current_add': 'fd%3D2024-12-30%2013%3A59%3A13%7C%7C%7Cep%3Dhttps%3A%2F%2Fwww.onlinedeurbeslagshop.nl%2Fp%2Fodshop-deurkruk-modern-haaks-op-rond-rozet-rvs%2F%7C%7C%7Crf%3D%28none%29',
            'sbjs_first_add': 'fd%3D2024-12-30%2013%3A59%3A13%7C%7C%7Cep%3Dhttps%3A%2F%2Fwww.onlinedeurbeslagshop.nl%2Fp%2Fodshop-deurkruk-modern-haaks-op-rond-rozet-rvs%2F%7C%7C%7Crf%3D%28none%29',
            'sbjs_current': 'typ%3Dtypein%7C%7C%7Csrc%3D%28direct%29%7C%7C%7Cmdm%3D%28none%29%7C%7C%7Ccmp%3D%28none%29%7C%7C%7Ccnt%3D%28none%29%7C%7C%7Ctrm%3D%28none%29%7C%7C%7Cid%3D%28none%29%7C%7C%7Cplt%3D%28none%29%7C%7C%7Cfmt%3D%28none%29%7C%7C%7Ctct%3D%28none%29',
            'sbjs_first': 'typ%3Dtypein%7C%7C%7Csrc%3D%28direct%29%7C%7C%7Cmdm%3D%28none%29%7C%7C%7Ccmp%3D%28none%29%7C%7C%7Ccnt%3D%28none%29%7C%7C%7Ctrm%3D%28none%29%7C%7C%7Cid%3D%28none%29%7C%7C%7Cplt%3D%28none%29%7C%7C%7Cfmt%3D%28none%29%7C%7C%7Ctct%3D%28none%29',
            'viewed_products': '265597',
            'hello_retail_id': '6772a732c7506829baa8f4f4',
            'sqzllocal': 'sqzl6772a733000004569024',
            '_ga': 'GA1.1.1743125280.1735567157',
            'FPID': 'FPID2.2.UHaholWNa3gkRmC5str5EGdScYwsa2jnbMrjGJRm0p4%3D.1735567157',
            '_gtmeec': 'e30%3D',
            '_fbp': 'fb.1.1735567158123.1365719055',
            'CookieConsent': '{stamp:%276VaSEE6fw0C2w5WVIS5/OPDLpEFismkXUScYoKyf8Ett4plIFbmwZA==%27%2Cnecessary:true%2Cpreferences:true%2Cstatistics:true%2Cmarketing:true%2Cmethod:%27explicit%27%2Cver:1%2Cutc:1735567177983%2Cregion:%27pk%27}',
            'client_bslstaid': '19239',
            'FPAU': '1.2.1211704414.1735567179',
            '_pin_unauth': 'dWlkPVkyVTFaVEJpTWpVdE9Ua3dZaTAwT1RnNUxUazVPVFl0TUdRellqQTRPRGN4TXpreA',
            'sqzl_disable_personalization_2': '1',
            'sqzl_vw': '%7B%221%22%3A%7B%22c%22%3A1%2C%22ex%22%3A1738181133%7D%2C%222%22%3A%7B%22c%22%3A1%2C%22ex%22%3A1738159157%7D%7D',
            'sqzl_disable_personalization_1': '1',
            'sbjs_udata': 'vst%3D3%7C%7C%7Cuip%3D%28none%29%7C%7C%7Cuag%3DMozilla%2F5.0%20%28Windows%20NT%2010.0%3B%20Win64%3B%20x64%29%20AppleWebKit%2F537.36%20%28KHTML%2C%20like%20Gecko%29%20Chrome%2F131.0.0.0%20Safari%2F537.36',
            'sbjs_session': 'pgs%3D1%7C%7C%7Ccpg%3Dhttps%3A%2F%2Fwww.onlinedeurbeslagshop.nl%2Fp%2Fodshop-deurkruk-modern-haaks-op-rond-rozet-rvs%2F',
            '__kla_id': 'eyJjaWQiOiJNalV6TkRZNE9EWXROakF5TnkwME5HSXdMVGt3TlRVdFlqZzBaVEJoTVdKak5qQXoiLCIkcmVmZXJyZXIiOnsidHMiOjE3MzU1NjcxNTQsInZhbHVlIjoiIiwiZmlyc3RfcGFnZSI6Imh0dHBzOi8vd3d3Lm9ubGluZWRldXJiZXNsYWdzaG9wLm5sL3Avb2RzaG9wLWRldXJrcnVrLW1vZGVybi1oYWFrcy1vcC1yb25kLXJvemV0LXJ2cy8ifSwiJGxhc3RfcmVmZXJyZXIiOnsidHMiOjE3MzU2NDA5NjYsInZhbHVlIjoiIiwiZmlyc3RfcGFnZSI6Imh0dHBzOi8vd3d3Lm9ubGluZWRldXJiZXNsYWdzaG9wLm5sL3Avb2RzaG9wLWRldXJrcnVrLW1vZGVybi1oYWFrcy1vcC1yb25kLXJvemV0LXJ2cy8ifX0=',
            'FPGSID': '1.1735640973.1735640973.G-DR5RN60R3Q.GwpTetAeX3RS9xpFQlakng',
            '_clck': 's7x35q%7C2%7Cfs6%7C0%7C1825',
            'FPLC': 'hsPKShm4vzZNzXlLK50DQNX5AfG5BtKWgLwQxXGcCoBR0HU2pwyjU7PKeqy0wTk3GCPVUPIY%2FWe5uOebovAvLqbUrzSd%2Fs%2BPx%2BlWKmuLrptY0f9A9Ax4fq5KpcGziA%3D%3D',
            '_uetsid': '4f3f0c10c6b611ef970e49d897d5aa73',
            '_uetvid': '4f3f2840c6b611efb8b951fee76eb3a8',
            'sqzl_session_id': '6773c792000001304581%7C1735640978.438',
            'client_bslstmatch': 'true-1735642778510',
            'client_bslstsid': '416801376-1735642778527',
            'client_bslstuid': 'B102093167.1735567178594-1782296978530',
            '_ga_DR5RN60R3Q': 'GS1.1.1735640970.3.1.1735641067.0.0.694769648',
        }

        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-US,en;q=0.9',
            'cache-control': 'max-age=0',
            'priority': 'u=0, i',
            'sec-ch-ua': '"Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
        }

        response = requests.get(
            url,
            cookies=cookies,
            headers=headers,
        )

        print(response, url)

        soup = BeautifulSoup(response.text, 'html.parser')
        try:
            title = soup.find("div",{"class":"woocommerce-product-details__short-description"}).text.replace("Lees meer","").strip()
        except:
            title = ""

        try:
            price = soup.find('p',{"class":"price"}).find("span",{"class":"woocommerce-Price-amount amount"}).text.replace("€","").strip()
        except:
            price = ""

        try:
            stock_info = soup.find('p',{"class":"stock in-stock"}).text.strip()
        except:
            stock_info = ""

        shipping_list = []
        try:
            shipping_info = soup.find("div",{"class":"shipping-list"}).find('ul').find_all('li')
            for shipping in shipping_info:
                shipping_list.append(shipping.text.strip())
        except:
            pass


        images_list = []
        try:
            find_images = soup.find("div",{"class":"woocommerce-product-gallery__wrapper"}).find_all('div')
            for images in find_images:
                images_list.append(images['data-thumb'])
        except:
            pass

        other_information_dict = {}
        try:
            other_information = soup.find("div",{"class":"product-description"}).find('tbody').find_all('tr')
            for info in other_information:
                information = info.find_all("td")
                other_info_key = information[0].text.replace(":","").strip()
                other_info_value = information[1].text.strip()
                other_information_dict.update({other_info_key:other_info_value})
        except:
            pass

        related_products_list = []
        try:
            related_products = soup.find_all("div",{"class":"related-product-item widget-product-item"})
            for related in related_products:
                related_product = related['data-gtm4wp_product_data']
                related_products_list.append(json.loads(related_product))
        except:
            pass

        try:
            all_description_info = soup.find("div",{"class":"product-description"}).text.strip()
        except:
            pass


        product_specifications_dict = {}
        try:
            product_specifications = soup.find('div',{"class":"specifications-table"}).find_all('div',{"class":"row"})
            for specifications in product_specifications:
                specifications_table = specifications.find_all('div',{"class":"item"})
                table_key = specifications_table[0].text.strip()
                table_value = specifications_table[1].text.strip()
                product_specifications_dict.update({table_key:table_value})
        except:
            pass

        data_payload = {
            'url':url,
            'title':title,
            "price":price,
            'stock_info':stock_info,
            "shipping_info":shipping_list,
            "images":images_list,
            "description":all_description_info
        }
        data_payload.update(other_information_dict)
        data_payload.update(product_specifications_dict)
        data_payload.update({"related_products":related_products_list})
        all_data.append(data_payload)

        properties_list.append(data_payload)
        folder_name = 'online_shop'

        if not os.path.exists(f"{folder_name}"):
            os.makedirs(folder_name)

        with open(f"{folder_name}/onlinedeurbeslagshop_thread_{idx}.json", "w", encoding="utf-8",) as f:
            json.dump(properties_list, f, indent=4)


if __name__ == "__main__":

    all_data = []
    onlinedeurbeslagshop_data = []
    with open('categories_urls.json', 'r', encoding='utf-8') as j:
        categories_urls = json.loads(j.read())

    for category_url in categories_urls:
        prouduct_urls_list = pagination(category_url)

        number_of_threads = 10
        sub_lists = divide_list(prouduct_urls_list, number_of_threads)
        loom = ThreadLoom(max_runner_cap=number_of_threads)

        for idx, urls in enumerate(sub_lists):
            loom.add_function(fetch_data, [urls, idx])
        loom.execute()

        for i in range(0,number_of_threads):
            with open(f"online_shop/onlinedeurbeslagshop_thread_{i}.json", 'r', encoding='utf-8') as a:
                new_data_scrap_data = json.loads(a.read())
            for shop_data in new_data_scrap_data:
                onlinedeurbeslagshop_data.append(shop_data)

        with open("onlinedeurbeslagshop_data.json", 'w', encoding='utf-8') as b:
            json.dump(onlinedeurbeslagshop_data, b, indent=4)

    flatten_json()
    


        
