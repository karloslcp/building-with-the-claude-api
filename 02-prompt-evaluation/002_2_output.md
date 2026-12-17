1. Parse an AWS S3 bucket name from a full S3 URI (e.g., 's3://my-bucket-name/path/to/object') and extract just the bucket name
```regex
s3://([^/]+)

```

2. Create a Python function that takes an AWS IAM policy dictionary and returns a list of all AWS service actions (e.g., 's3:GetObject', 'dynamodb:Query') referenced in the policy's Statement actions
```python
def extract_service_actions(policy):
    """
    Extract all AWS service actions from an IAM policy dictionary.
    
    Args:
        policy (dict): An AWS IAM policy dictionary containing a 'Statement' key
        
    Returns:
        list: A list of all service actions found in the policy
        
    Raises:
        TypeError: If policy is not a dictionary
        ValueError: If policy doesn't contain a 'Statement' key
        
    Example:
        >>> policy = {
        ...     "Version": "2012-10-17",
        ...     "Statement": [
        ...         {
        ...             "Effect": "Allow",
        ...             "Action": ["s3:GetObject", "s3:PutObject"],
        ...             "Resource": "arn:aws:s3:::my-bucket/*"
        ...         },
        ...         {
        ...             "Effect": "Allow",
        ...             "Action": "dynamodb:Query",
        ...             "Resource": "arn:aws:dynamodb:*:*:table/MyTable"
        ...         }
        ...     ]
        ... }
        >>> extract_service_actions(policy)
        ['s3:GetObject', 's3:PutObject', 'dynamodb:Query']
    """
    
    # Input validation
    if not isinstance(policy, dict):
        raise TypeError(f"Policy must be a dictionary, got {type(policy).__name__}")
    
    if "Statement" not in policy:
        raise ValueError("Policy must contain a 'Statement' key")
    
    statements = policy["Statement"]
    
    # Ensure statements is a list
    if not isinstance(statements, list):
        raise ValueError("Statement must be a list")
    
    actions = []
    
    for statement in statements:
        if not isinstance(statement, dict):
            continue
        
        # Get Action(s) from the statement
        action_data = statement.get("Action")
        
        if action_data is None:
            continue
        
        # Action can be a string or a list of strings
        if isinstance(action_data, str):
            actions.append(action_data)
        elif isinstance(action_data, list):
            actions.extend(action_data)
    
    return actions


# Test cases
if __name__ == "__main__":
    # Test 1: Basic policy with multiple actions
    policy1 = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": ["s3:GetObject", "s3:PutObject"],
                "Resource": "arn:aws:s3:::my-bucket/*"
            },
            {
                "Effect": "Allow",
                "Action": "dynamodb:Query",
                "Resource": "arn:aws:dynamodb:*:*:table/MyTable"
            }
        ]
    }
    
    print("Test 1 - Basic policy:")
    result1 = extract_service_actions(policy1)
    print(f"Result: {result1}")
    print(f"Expected: ['s3:GetObject', 's3:PutObject', 'dynamodb:Query']")
    print()
    
    # Test 2: Policy with wildcard action
    policy2 = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": "*",
                "Resource": "*"
            }
        ]
    }
    
    print("Test 2 - Wildcard action:")
    result2 = extract_service_actions(policy2)
    print(f"Result: {result2}")
    print(f"Expected: ['*']")
    print()
    
    # Test 3: Policy with service wildcard
    policy3 = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": "ec2:*",
                "Resource": "*"
            }
        ]
    }
    
    print("Test 
```

3. Generate a JSON template for an AWS CloudFormation parameter that accepts an EC2 instance type with validation constraints (t2.micro, t2.small, t3.micro, t3.small only), includes a description, and sets t2.micro as the default
```json{
  "InstanceType": {
    "Type": "String",
    "Description": "EC2 instance type for the application server",
    "Default": "t2.micro",
    "AllowedValues": [
      "t2.micro",
      "t2.small",
      "t3.micro",
      "t3.small"
    ],
    "ConstraintDescription": "Must be one of the following EC2 instance types: t2.micro, t2.small, t3.micro, or t3.small"
  }
}
```

