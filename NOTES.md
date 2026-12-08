# NetSentinel – Notes

## Day 1: ML vocabulary

### 1. Model
- In my words: The set of rules a computer learns from examples. You give it inputs and it gives back a prediction.
- Networking example: A trained model looks at a flow (port, bytes, packets, duration) and outputs "BENIGN" or "DDoS". It works like a firewall rule set, except it learned the rules from data instead of an engineer writing them.

### 2. Feature
- In my words: One input the model looks at, or one "clue". Features are the columns in the data table.
- Networking example: Values from a NetFlow/IPFIX record, such as destination port, protocol, bytes per flow, packets per flow, flow duration, packets/sec and TCP flags.

### 3. Label
- In my words: The correct answer for each example. It's what the model tries to predict.
- Networking example: In CIC-IDS2017, every flow has a label like BENIGN, DDoS, PortScan or FTP-Patator (brute force).

### 4. Training
- In my words: Showing the model many labeled examples so it can learn how features relate to labels. Afterward you test it on data it has never seen, the same way you'd study practice questions and then sit the real CCNA exam.
- Networking example: Train on 80% of the CIC-IDS2017 flows, then check how well the model spots attacks in the other 20%.

### 5. Supervised vs. unsupervised
- Supervised in my words: Learns from data that has labels and predicts the label for new data.
- Unsupervised in my words: Learns from data that has no labels. It finds patterns, groups or anything unusual on its own.
- Networking example of each:
  - Supervised (Phase 3): A Random Forest trained on labeled CIC-IDS2017 flows to classify normal vs. attack.
  - Unsupervised (Phase 5): An autoencoder that learns what normal traffic looks like and flags anything that doesn't fit, including zero-day attacks nobody has labeled yet.

## Self-check answers

1. Firewall rule vs. model: A firewall rule is logic a person writes by hand ("block port 23"). A model learns its rules from examples, so it can catch patterns nobody thought to write down.
2. 3 NetFlow features: Bytes per flow, packets per flow, flow duration. Destination port, protocol and TCP flags also work.
3. CIC-IDS2017 with labels: Supervised, because each row comes with the right answer.
4. Unsupervised for zero-days: A zero-day has no label yet. An unsupervised model learns what normal looks like and flags anything different, even attacks it has never seen.

## Questions I still have
-
