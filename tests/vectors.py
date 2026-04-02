"""Common test data vectors for tests."""

LONG_TEXT = (
    "The quick brown fox jumps over the lazy dog\n"
    "Съешь ещё этих мягких французских булок, да выпей чаю\n"
)

VECTORS_256 = {
    b"": "3f539a213e97c802cc229d474c6aa32a825a360b2a933a949fd925208d9ce1bb",
    b"test": "12a50838191b5504f1e5f2fd078714cf6b592b9d29af99d0b10d8d02881c3857",
    LONG_TEXT: "50bfda00f376f9ab532c75b8b8cf6ea0bfc5bd52617b321fea319eed27cd2394",
}

VECTORS_512 = {
    b"": (
        "8e945da209aa869f0455928529bcae4679e9873ab707b55315f56ceb98bef0a7"
        "362f715528356ee83cda5f2aac4c6ad2ba3a715c1bcd81cb8e9f90bf4c1c1a8a"
    ),
    b"test": (
        "7200bf5dea560f0d7960d07fdc8874ad9f3b86ece2e45f5502ae2e176f2c928e"
        "0e581152281f5aee818318bed7cbe6aa69999589234723ceb33175598365b5c8"
    ),
    LONG_TEXT: (
        "65569c457020be92fcc5ab224561a9bb21ab488b7bcc84885789821126a2bf89"
        "43ab96604b7ec5179cc8f8526106ff58c6a27c5606339eb6b15207232c2da972"
    ),
}
