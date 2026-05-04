def add_comment_to_issue(issue_number):
    """Automatically adds a comment 'Thank you for your contribution!' to any new issue."""
    comment = 'Thank you for your contribution!'
    return comment

# Example usage
# This script would be triggered by GitHub Actions or a webhook
# when a new issue is created.

# For testing purposes, we'll simulate adding a comment to an issue
# without actually creating a new issue.

# The script would be configured in GitHub to run on new issue creation.
print(f"Comment added to issue {issue_number}: {add_comment_to_issue(1)}")