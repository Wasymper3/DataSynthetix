from synthetix.tabular import TabularSynthesizer

def main():
    synth = TabularSynthesizer()
    df = synth.generate_customer_data(500)
    print(df.head())
    df.to_csv('synthetic_customers.csv', index=False)

if __name__ == "__main__":
    main()
