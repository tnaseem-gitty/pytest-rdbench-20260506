def test_cafd_includes_carriage_return(capfd):
    print('Greetings from DOS', end='\r')
    out, err = capfd.readouterr()
    assert out.endswith('\r')

if __name__ == "__main__":
    test_cafd_includes_carriage_return(None)
