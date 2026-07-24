from backend.services.qr_service import qr_data_uri
if __name__ == '__main__':
    import sys; print(qr_data_uri(sys.argv[1] if len(sys.argv)>1 else 'framevault'))
