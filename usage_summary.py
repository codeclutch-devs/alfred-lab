def summarize_usage(records):
    result = {
        "requests": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
    }
    for record in records:
        i = record["input_tokens"]
        o = record["output_tokens"]
        if type(i) is not int or type(o) is not int:
            raise ValueError("Invalid token counts")
        if i < 0 or o < 0:
            raise ValueError("Negative token counts")
        result["requests"] += 1
        result["input_tokens"] += i
        result["output_tokens"] += o
        result["total_tokens"] += i + o
    return result
