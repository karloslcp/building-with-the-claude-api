1. Parse an AWS S3 bucket name from a full S3 URI (e.g., 's3://my-bucket-name/path/to/object') and extract just the bucket name
```regex
^s3://([a-zA-Z0-9._-]+)(?:/|$)

```

2. Create a Python function that takes an AWS IAM policy dictionary and returns a list of all AWS service actions (e.g., 's3:GetObject', 'dynamodb:Query') referenced in the policy's Statement actions
```python
def extract_service_actions(policy):
    """
    Extract all AWS service actions from an IAM policy dictionary.
    
    Args:
        policy (dict): An AWS IAM policy dictionary containing a 'Statement' key
        
    Returns:
        list: A list of all AWS service actions found in the policy
        
    Example:
        >>> policy = {
        ...     "Statement": [
        ...         {
        ...             "Effect": "Allow",
        ...             "Action": ["s3:GetObject", "s3:PutObject"],
        ...             "Resource": "arn:aws:s3:::mybucket/*"
        ...         },
        ...         {
        ...             "Effect": "Allow",
        ...             "Action": "dynamodb:Query",
        ...             "Resource": "arn:aws:dynamodb:*:*:table/mytable"
        ...         }
        ...     ]
        ... }
        >>> extract_service_actions(policy)
        ['s3:GetObject', 's3:PutObject', 'dynamodb:Query']
    """
    actions = []
    
    # Check if policy has Statement key
    if not isinstance(policy, dict) or 'Statement' not in policy:
        return actions
    
    statements = policy['Statement']
    
    # Handle case where Statement is not a list
    if not isinstance(statements, list):
        statements = [statements]
    
    # Iterate through each statement
    for statement in statements:
        if not isinstance(statement, dict):
            continue
        
        # Get Action(s) from the statement
        action_data = statement.get('Action')
        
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
        "Statement": [
            {
                "Effect": "Allow",
                "Action": ["s3:GetObject", "s3:PutObject"],
                "Resource": "arn:aws:s3:::mybucket/*"
            },
            {
                "Effect": "Allow",
                "Action": "dynamodb:Query",
                "Resource": "arn:aws:dynamodb:*:*:table/mytable"
            }
        ]
    }
    print("Test 1:", extract_service_actions(policy1))
    # Expected: ['s3:GetObject', 's3:PutObject', 'dynamodb:Query']
    
    # Test 2: Policy with wildcard actions
    policy2 = {
        "Statement": [
            {
                "Effect": "Allow",
                "Action": "s3:*",
                "Resource": "*"
            }
        ]
    }
    print("Test 2:", extract_service_actions(policy2))
    # Expected: ['s3:*']
    
    # Test 3: Policy with multiple statements and mixed action formats
    policy3 = {
        "Statement": [
            {
                "Effect": "Allow",
                "Action": ["lambda:InvokeFunction", "lambda:CreateFunction"],
                "Resource": "arn:aws:lambda:*:*:function/*"
            },
            {
                "Effect": "Deny",
                "Action": ["iam:DeleteUser", "iam:DeleteRole"],
                "Resource": "*"
            }
        ]
    }
    print("Test 3:", extract_service_actions(policy3))
    # Expected: ['lambda:InvokeFunction', 'lambda:CreateFunction', 'iam:DeleteUser', 'iam:DeleteRole']
    
    # Test 4: Empty policy
    policy4 = {"Statement": []}
    print("Test 4:", extract_service_actions(policy4))
    # Expected: []
    
    # Test 5: Policy without Statement key
    policy5 =
```

3. Generate a JSON template for an AWS CloudFormation parameter that accepts an EC2 instance type with validation constraints (t2.micro, t2.small, t3.micro, t3.small only), includes a description, and sets t2.micro as the default
```json
{
  "InstanceType": {
    "Type": "String",
    "Description": "EC2 instance type for the deployment",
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

