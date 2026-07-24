from backend.services.label_service import LabelService
if __name__ == '__main__':
    print(LabelService().render({'product_id':'DEMO','item_name':'Demo Label','manufacturer_name':'Demo','production_state':'needs verification','verification_status':'needs verification'}))
