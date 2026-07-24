from backend.services.label_service import LabelService
if __name__ == '__main__':
    print(LabelService().render({'sku':'DEMO','name':'Demo Label','price':0}))
