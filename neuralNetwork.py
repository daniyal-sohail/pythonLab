from keras.models import Sequential
from keras.layers import LSTM, GRU, SimpleRNN, Dense

model = Sequential([
    LSTM(100, activation='tanh', return_sequences=True, input_shape=(time_steps, features)),
    GRU(60, activation='tanh', return_sequences=True),
    SimpleRNN(40, activation='tanh'),
    Dense(1, activation='sigmoid')  # binary classification
])
